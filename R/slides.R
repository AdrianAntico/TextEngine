# PowerPoint export. R validates arguments, Saves the native component, and
# runs the installed Python writer. The manifest executor is always "python".

.te_slide_stop <- function(code, component_id, part, detail) {
  stop(paste0(code, ": ", component_id, ": ", part, ": ", detail), call. = FALSE)
}

.te_export_format <- function(path, format) {
  if (!is.null(format)) {
    if (!is.character(format) || length(format) != 1L || is.na(format) || !format %in% c("html", "pptx")) .te_fail("Export format is html or pptx")
    return(format)
  }
  extension <- tolower(tools::file_ext(path))
  if (identical(extension, "html")) return("html")
  if (identical(extension, "pptx")) return("pptx")
  .te_fail("Export format is html or pptx; the extension did not select one")
}

.te_emu <- function(value, component_id, part, positive = FALSE) {
  if (is.logical(value) || !is.integer(value) || length(value) != 1L || is.na(value)) {
    .te_slide_stop("SLIDES_FRAME", component_id, part, "integers in EMU are required")
  }
  if (isTRUE(positive) && value <= 0L) .te_slide_stop("SLIDES_FRAME", component_id, part, "width and height must be greater than zero")
  if (!isTRUE(positive) && value < 0L) .te_slide_stop("SLIDES_FRAME", component_id, part, "left and top must be zero or positive")
  value
}

PptxFrameParams <- function(left, top, width, height) {
  left <- .te_emu(left, "frame", "left")
  top <- .te_emu(top, "frame", "top")
  width <- .te_emu(width, "frame", "width", TRUE)
  height <- .te_emu(height, "frame", "height", TRUE)
  structure(list(left = left, top = top, width = width, height = height), class = c("PptxFrameParams", "list"))
}

.te_slide_bool <- function(value, component_id, part) {
  if (!is.logical(value) || length(value) != 1L || is.na(value)) .te_slide_stop("SLIDES_UNSUPPORTED", component_id, part, "title, caption, and sidecar must be booleans")
  value
}

SlideExportParams <- function(fallback = "picture", picture = NULL, title = FALSE, caption = FALSE, alt_text = NULL, values = "display", sidecar = TRUE) {
  if (!is.character(fallback) || length(fallback) != 1L || is.na(fallback) || !fallback %in% c("picture", "refuse")) {
    .te_slide_stop("SLIDES_UNSUPPORTED", "SlideExportParams", "fallback", "expected picture or refuse")
  }
  if (!is.null(picture) && (!is.character(picture) || length(picture) != 1L || is.na(picture))) {
    .te_slide_stop("SLIDES_PICTURE_REQUIRED", "SlideExportParams", "picture", "path to a PNG is required")
  }
  title <- .te_slide_bool(title, "SlideExportParams", "title")
  caption <- .te_slide_bool(caption, "SlideExportParams", "caption")
  sidecar <- .te_slide_bool(sidecar, "SlideExportParams", "sidecar")
  if (!is.null(alt_text) && (!is.character(alt_text) || length(alt_text) != 1L || is.na(alt_text))) {
    .te_slide_stop("SLIDES_UNSUPPORTED", "SlideExportParams", "alt_text", "alt_text must be a string or null")
  }
  if (!is.character(values) || length(values) != 1L || is.na(values) || !values %in% c("display", "exact")) {
    .te_slide_stop("SLIDES_UNSUPPORTED", "SlideExportParams", "values", "expected display or exact")
  }
  structure(list(fallback = fallback, picture = picture, title = title, caption = caption, alt_text = alt_text, values = values, sidecar = sidecar), class = c("SlideExportParams", "list"))
}

SlideTargetParams <- function(path, index) {
  if (!is.character(path) || length(path) != 1L || is.na(path) || !endsWith(tolower(path), ".pptx")) {
    .te_slide_stop("SLIDES_TARGET", "SlideTargetParams", "path", "an existing .pptx path is required")
  }
  if (is.logical(index) || !is.integer(index) || length(index) != 1L || is.na(index) || index < 0L) {
    .te_slide_stop("SLIDES_TARGET", "SlideTargetParams", "index", "a zero-based integer is required")
  }
  structure(list(path = path, index = index), class = c("SlideTargetParams", "list"))
}

.te_checked_frame <- function(frame, component_id) {
  if (!inherits(frame, "PptxFrameParams")) .te_slide_stop("SLIDES_FRAME", component_id, "PptxFrameParams", "Use PptxFrameParams with named arguments")
  .te_emu(frame$left, component_id, "left")
  .te_emu(frame$top, component_id, "top")
  .te_emu(frame$width, component_id, "width", TRUE)
  .te_emu(frame$height, component_id, "height", TRUE)
  frame
}

.te_checked_options <- function(options, component_id) {
  if (is.null(options)) options <- SlideExportParams()
  if (!inherits(options, "SlideExportParams")) .te_slide_stop("SLIDES_UNSUPPORTED", component_id, "SlideExportParams", "Use SlideExportParams with named arguments")
  SlideExportParams(fallback = options$fallback, picture = options$picture, title = options$title, caption = options$caption, alt_text = options$alt_text, values = options$values, sidecar = options$sidecar)
}

.te_is_windowsapps <- function(path) {
  is.character(path) && length(path) == 1L && !is.na(path) && grepl("(^|[/\\\\])WindowsApps([/\\\\]|$)", path, ignore.case = TRUE)
}

.te_pathexts <- function() {
  if (.Platform$OS.type != "windows") return("")
  raw <- unlist(strsplit(Sys.getenv("PATHEXT", ".COM;.EXE;.BAT;.CMD"), ";", fixed = TRUE), use.names = FALSE)
  unique(c(raw[nzchar(raw)], ".COM", ".EXE", ".BAT", ".CMD", ""))
}

# Every PATH hit, not only the first. The Windows Store alias is often first.
.te_command_paths <- function(name) {
  dirs <- unique(unlist(strsplit(Sys.getenv("PATH", ""), .Platform$path.sep, fixed = TRUE), use.names = FALSE))
  dirs <- dirs[nzchar(dirs)]
  found <- character()
  for (dir in dirs) {
    for (ext in .te_pathexts()) {
      candidate <- file.path(dir, paste0(name, ext))
      if (!file.exists(candidate)) next
      found <- c(found, tryCatch(normalizePath(candidate, winslash = "/", mustWork = TRUE), error = function(e) ""))
    }
  }
  unique(found[nzchar(found)])
}

.te_python_probe <- function(command) {
  if (!length(command) || anyNA(command) || !all(nzchar(command))) return(NULL)
  if (any(vapply(command, .te_is_windowsapps, logical(1), USE.NAMES = FALSE))) return(NULL)
  if (!file.exists(command[[1L]])) return(NULL)
  script <- tempfile("textengine-python-probe-", fileext = ".py")
  out <- tempfile("textengine-python-exe-")
  on.exit(unlink(c(script, out)), add = TRUE)
  writeLines(c("import sys", "print(sys.executable)"), script)
  status <- tryCatch(
    suppressWarnings(system2(command[[1L]], c(command[-1L], script), stdout = out, stderr = FALSE)),
    error = function(e) NA_integer_
  )
  if (!identical(status, 0L) || !file.exists(out)) return(NULL)
  exe <- trimws(paste(readLines(out, warn = FALSE), collapse = "\n"))
  if (!nzchar(exe) || .te_is_windowsapps(exe) || !file.exists(exe)) return(NULL)
  tryCatch(normalizePath(exe, winslash = "/", mustWork = TRUE), error = function(e) NULL)
}

.te_python <- function(component_id) {
  configured <- trimws(Sys.getenv("TEXTENGINE_PYTHON", ""))
  if (nzchar(configured)) {
    exe <- .te_python_probe(configured)
    if (is.null(exe)) {
      .te_slide_stop("SLIDES_UNAVAILABLE", component_id, "python", paste0("TEXTENGINE_PYTHON does not run (", configured, "). Set TEXTENGINE_PYTHON to a Python interpreter that runs."))
    }
    return(exe)
  }
  for (launcher in .te_command_paths("py")) {
    exe <- .te_python_probe(c(launcher, "-3"))
    if (!is.null(exe)) return(exe)
  }
  for (name in c("python", "python3")) {
    for (candidate in .te_command_paths(name)) {
      exe <- .te_python_probe(candidate)
      if (!is.null(exe)) return(exe)
    }
  }
  .te_slide_stop("SLIDES_UNAVAILABLE", component_id, "python", "No Python interpreter runs. Set TEXTENGINE_PYTHON to a Python interpreter that runs.")
}

.te_slides_json <- function(value) {
  jsonlite::toJSON(unclass(value), auto_unbox = TRUE, null = "null", digits = NA)
}

# Some R builds pass system2 arguments through a shell, which strips JSON quotes.
.te_shell_eats_quotes <- local({
  cache <- new.env(parent = emptyenv())
  function(python) {
    if (exists(python, cache, inherits = FALSE)) return(get(python, cache))
    script <- tempfile("textengine-quote-", fileext = ".py")
    out <- tempfile("textengine-quote-")
    writeLines("import sys\nopen(sys.argv[1], 'w', encoding='utf-8').write(sys.argv[2])\n", script)
    payload <- "{\"a\":1}"
    system2(python, c(script, out, payload), stdout = FALSE, stderr = FALSE)
    got <- if (file.exists(out)) paste(readLines(out, warn = FALSE), collapse = "\n") else ""
    unlink(c(script, out))
    assign(python, !identical(got, payload), cache)
    get(python, cache)
  }
})

.te_arg <- function(python, value) {
  value <- as.character(value)
  if (isTRUE(.te_shell_eats_quotes(python))) shQuote(value) else value
}

# R's launcher prepends its own library directory to LD_LIBRARY_PATH. A system
# libpython with the same SONAME is then the one that starts, and this
# interpreter's site-packages disappear. Search the lib directory beside the
# interpreter first. system2(env=) is not used: on Unix it pastes those
# strings into the shell command. Windows has no LD_LIBRARY_PATH search.
.te_python_lib <- function(python) {
  if (.Platform$OS.type == "windows") return(NULL)
  lib <- file.path(dirname(dirname(python)), "lib")
  if (!dir.exists(lib)) return(NULL)
  lib <- tryCatch(normalizePath(lib, winslash = "/", mustWork = TRUE), error = function(e) "")
  if (!nzchar(lib)) return(NULL)
  lib
}

.te_slides_run <- function(command, component, target, index, frame, options) {
  python <- .te_python(component)
  stdout <- tempfile("textengine-slides-")
  stderr <- tempfile("textengine-slides-err-")
  on.exit(unlink(c(stdout, stderr)), add = TRUE)
  args <- c("-m", "textengine.slides", command, "--component", .te_arg(python, component), "--target", .te_arg(python, target), "--index", .te_arg(python, index), "--options", .te_arg(python, .te_slides_json(options)))
  if (!is.null(frame)) args <- c(args, "--frame", .te_arg(python, .te_slides_json(frame)))
  lib <- .te_python_lib(python)
  if (!is.null(lib)) {
    old <- Sys.getenv("LD_LIBRARY_PATH", unset = NA_character_)
    current <- if (is.na(old)) "" else old
    parts <- if (nzchar(current)) strsplit(current, ":", fixed = TRUE)[[1L]] else character()
    parts <- parts[nzchar(parts) & parts != lib]
    Sys.setenv(LD_LIBRARY_PATH = paste(c(lib, parts), collapse = ":"))
    on.exit({
      if (is.na(old)) Sys.unsetenv("LD_LIBRARY_PATH") else Sys.setenv(LD_LIBRARY_PATH = old)
    }, add = TRUE)
  }
  status <- system2(python, args, stdout = stdout, stderr = stderr)
  if (!identical(status, 0L)) {
    message <- paste(readLines(stderr, warn = FALSE), collapse = "\n")
    if (!nzchar(message)) message <- paste0("SLIDES_UNAVAILABLE: ", component, ": python: install textengine-py[slides]")
    stop(message, call. = FALSE)
  }
  jsonlite::fromJSON(stdout, simplifyVector = FALSE)
}

.te_export_slides <- function(document, path, frame, options) {
  d <- .te_validate(document)
  frame <- if (is.null(frame)) NULL else .te_checked_frame(frame, d$id)
  options <- .te_checked_options(options, d$id)
  component <- tempfile("textengine-component-", fileext = ".json")
  on.exit(unlink(component), add = TRUE)
  Save(d, component)
  .te_slides_run("export", component, path, 0L, frame, options)
}

AddToSlide <- function(document, slide, PptxFrameParams, SlideExportParams = NULL) {
  d <- .te_validate(document)
  if (!inherits(slide, "SlideTargetParams")) .te_slide_stop("SLIDES_TARGET", d$id, "slide", "R AddToSlide requires SlideTargetParams")
  if (!file.exists(slide$path)) .te_slide_stop("SLIDES_TARGET", d$id, "path", "an existing .pptx file is required")
  frame <- .te_checked_frame(PptxFrameParams, d$id)
  options <- .te_checked_options(SlideExportParams, d$id)
  component <- tempfile("textengine-component-", fileext = ".json")
  on.exit(unlink(component), add = TRUE)
  Save(d, component)
  .te_slides_run("add", component, slide$path, slide$index, frame, options)
}
