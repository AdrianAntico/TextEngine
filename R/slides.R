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

.te_python <- function(component_id) {
  python <- Sys.getenv("TEXTENGINE_PYTHON", "")
  if (!nzchar(python)) python <- Sys.which("python3")
  if (!nzchar(python)) python <- Sys.which("python")
  if (!nzchar(python)) .te_slide_stop("SLIDES_UNAVAILABLE", component_id, "python", "install textengine[slides] and set TEXTENGINE_PYTHON or python3 on PATH")
  python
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

.te_slides_run <- function(command, component, target, index, frame, options) {
  python <- .te_python(component)
  stdout <- tempfile("textengine-slides-")
  stderr <- tempfile("textengine-slides-err-")
  on.exit(unlink(c(stdout, stderr)), add = TRUE)
  args <- c("-m", "textengine.slides", command, "--component", .te_arg(python, component), "--target", .te_arg(python, target), "--index", .te_arg(python, index), "--options", .te_arg(python, .te_slides_json(options)))
  if (!is.null(frame)) args <- c(args, "--frame", .te_arg(python, .te_slides_json(frame)))
  status <- system2(python, args, stdout = stdout, stderr = stderr)
  if (!identical(status, 0L)) {
    message <- paste(readLines(stderr, warn = FALSE), collapse = "\n")
    if (!nzchar(message)) message <- paste0("SLIDES_UNAVAILABLE: ", component, ": python: install textengine[slides]")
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
