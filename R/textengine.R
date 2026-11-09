.te_fail <- function(message) stop(paste0("TEXTENGINE: ", message), call. = FALSE)
.te_id <- function(id = NULL) { if (is.null(id)) id <- basename(tempfile("n-")); .te_scalar(id, "id"); id }
.te_schema <- function() jsonlite::fromJSON(system.file("assets/schema.json", package = "TextEngine", mustWork = TRUE), simplifyVector = FALSE)
StyleParams <- function(show = TRUE, align = "left", color = NULL, background = NULL, font_size = NULL, tooltip = NULL) structure(list(show = show, align = align, color = color, background = background, font_size = font_size, tooltip = tooltip), class = c("StyleParams", "list"))
TypographyParams <- function(font_family = "serif", font_size = 18L, line_height = 1.75, max_width = 860L) structure(list(font_family = font_family, font_size = font_size, line_height = line_height, max_width = max_width), class = c("TypographyParams", "list"))
EditorParams <- function(editable = TRUE, toolbar = TRUE, navigation = TRUE) structure(list(editable = editable, toolbar = toolbar, navigation = navigation), class = c("EditorParams", "list"))
ThemeParams <- function(mode = "paper", accent = NULL) structure(list(mode = mode, accent = accent), class = c("ThemeParams", "list"))
.te_config <- function(value, kind) { if (!inherits(value, kind)) .te_fail(paste("Use", kind, "with named arguments")); unclass(value) }
.te_record <- function(value, spec) {
  if (!is.list(value) || anyDuplicated(names(value)) || length(setdiff(names(value), names(spec)))) .te_fail("Unknown or malformed configuration")
  for (key in names(value)) .te_scalar(value[[key]], spec[[key]])
}
.te_scalar <- function(v, type) {
  if (startsWith(type, "nullable")) { if (is.null(v)) return(invisible(TRUE)); type <- switch(type, nullableColor = "color", nullableString = "string", nullableSize = "size") }
  scalar <- length(v) == 1L && !is.na(v) && !is.list(v)
  ok <- FALSE
  if (type == "string") ok <- scalar && is.character(v)
  else if (type == "id") ok <- scalar && is.character(v) && grepl("^[A-Za-z][A-Za-z0-9_-]{0,95}$", v)
  else if (type == "imageUrl" && scalar && is.character(v) && grepl("^data:image/(png|jpeg|webp|gif);base64,[A-Za-z0-9+/]+={0,2}$",v)) ok <- TRUE
  else if (type %in% c("url", "imageUrl")) ok <- scalar && is.character(v) && grepl("^(https?://[^[:space:]<>\"[:cntrl:]]+|mailto:[^[:space:]<>\"[:cntrl:]]+|#[A-Za-z][A-Za-z0-9_-]*)$", v, ignore.case = TRUE) && (type != "imageUrl" || startsWith(v, "https://"))
  else if (type == "color") ok <- scalar && is.character(v) && grepl("^#[0-9a-fA-F]{6}$", v)
  else if (type == "boolean") ok <- scalar && is.logical(v)
  else if (type %in% c("level", "size", "positive", "width", "lineheight")) {
    bounds <- switch(type, level = c(1, 6), size = c(10, 72), positive = c(1, 1000000), width = c(320, 1400), lineheight = c(1, 2.5))
    ok <- scalar && is.numeric(v) && is.finite(v) && v >= bounds[1] && v <= bounds[2] && (type == "lineheight" || v == trunc(v))
  } else if (type == "align") ok <- scalar && v %in% c("left", "center", "right", "justify")
  else if (type == "mode") ok <- scalar && v %in% c("paper", "ink")
  else if (type == "font") ok <- scalar && v %in% c("serif", "sans")
  else if (type == "listType") ok <- is.null(v) || (scalar && v %in% c("1","a","A","i","I"))
  else if (type == "target") ok <- is.null(v) || (scalar && v %in% c("_blank", "_self"))
  else if (type == "language") ok <- is.null(v) || (scalar && v %in% c("plaintext", "python", "r", "javascript", "json", "sql", "bash"))
  else if (type == "style") { .te_record(v, .te_schema()$style); return(invisible(TRUE)) }
  if (!isTRUE(ok)) .te_fail(paste("Invalid", type, "value"))
  invisible(TRUE)
}
.te_inline <- function(content) {
  if (is.character(content) && length(content) == 1L && !is.na(content)) return(if(nzchar(content)) list(list(type = "text", text = content)) else list())
  if (!is.list(content)) .te_fail("Content must be text or typed inline nodes")
  content
}
.te_node <- function(kind, content = NULL, id = NULL, style = StyleParams(), attrs = list()) {
  node <- list(type = kind, attrs = c(list(id = .te_id(id), style = .te_config(style, "StyleParams")), attrs))
  if (!is.null(content)) node$content <- content
  node
}
Span <- function(text, bold = FALSE, italic = FALSE, underline = FALSE, strike = FALSE, code = FALSE, StyleParams = NULL) {
  .te_scalar(text, "string"); marks <- list()
  flags <- list(bold = bold, italic = italic, underline = underline, strike = strike, code = code)
  for (key in names(flags)) { .te_scalar(flags[[key]], "boolean"); if(flags[[key]]) marks <- append(marks, list(list(type = key))) }
  if (!is.null(StyleParams)) marks <- append(marks, list(list(type = "spanStyle", attrs = list(style = .te_config(StyleParams, "StyleParams")))))
  node <- list(type = "text", text = text); if (length(marks)) node$marks <- marks
  node
}
Link <- function(text, href) { .te_scalar(href, "url"); n <- Span(text); n$marks <- list(list(type = "link", attrs = list(href = href, target = "_blank", rel = "noopener noreferrer"))); n }
Paragraph <- function(content = "", id = NULL, StyleParams = NULL) .te_node("paragraph", .te_inline(content), id, if(is.null(StyleParams)) TextEngine::StyleParams() else StyleParams)
Heading <- function(content, level = 2L, id = NULL, StyleParams = NULL) .te_node("heading", .te_inline(content), id, if(is.null(StyleParams)) TextEngine::StyleParams() else StyleParams, list(level = level))
Quote <- function(content, id = NULL, StyleParams = NULL) .te_node("blockquote", content, id, if(is.null(StyleParams)) TextEngine::StyleParams() else StyleParams)
List <- function(items, ordered = FALSE, start = 1L, id = NULL, StyleParams = NULL) {
  .te_scalar(ordered, "boolean")
  children <- lapply(items, function(x) .te_node("listItem", if(is.character(x)) list(Paragraph(x)) else x))
  .te_node(if(ordered) "orderedList" else "bulletList", children, id, if(is.null(StyleParams)) TextEngine::StyleParams() else StyleParams, if(ordered) list(start = start, type = NULL) else list())
}
Equation <- function(latex, inline = FALSE, id = NULL) {
  .te_scalar(inline, "boolean"); if(inline) list(type = "inlineMath", attrs = list(latex = latex)) else .te_node("blockMath", id = id, attrs = list(latex = latex))
}
Code <- function(text, language = "plaintext", id = NULL) .te_node("codeBlock", .te_inline(text), id, attrs = list(language = language))
Metric <- function(label, value, unit = "", uncertainty = "", source = "", id = NULL, StyleParams = NULL) {
  if (!is.character(value) || length(value) != 1L || is.na(value) || !grepl("^[+-]?(?:[0-9]+(?:\\.[0-9]*)?|\\.[0-9]+)(?:[eE][+-]?[0-9]+)?$", value, perl = TRUE)) .te_fail("Metric value must be exact decimal text")
  .te_node("metric", id = id, style = if(is.null(StyleParams)) TextEngine::StyleParams() else StyleParams, attrs = list(label = label, value = value, unit = unit, uncertainty = uncertainty, source = source))
}
Citation <- function(target, label) list(type = "citation", attrs = list(target = target, label = label))
Reference <- function(label, content, href, id = NULL) .te_node("reference", .te_inline(content), id, attrs = list(label = label, href = href))
Footnote <- function(label, content, id = NULL) .te_node("footnote", .te_inline(content), id, attrs = list(label = label))
Disclosure <- function(summary, content, open = FALSE, id = NULL) .te_node("disclosure", content, id, attrs = list(summary = summary, open = open))
Placeholder <- function(kind, label, reference = "", id = NULL) .te_node("placeholder", id = id, attrs = list(kind = kind, label = label, reference = reference))
Image <- function(src, alt, caption = "", id = NULL) .te_node("image", id = id, attrs = list(src = src, alt = alt, caption = caption))
.te_no_duplicates <- function(x) {
  if(is.list(x)) { if(anyDuplicated(names(x))) .te_fail("Duplicate object key"); for(v in x) .te_no_duplicates(v) }
  invisible(TRUE)
}
.te_validate <- function(d) {
  .te_no_duplicates(d)
  expected <- c("format", "version", "id", "title", "theme", "typography", "editor", "content")
  if (!is.list(d) || anyDuplicated(names(d)) || !setequal(names(d), expected) || !identical(d$format, "TextEngine") || (!is.numeric(d$version) || length(d$version)!=1L || !identical(as.numeric(d$version), 1))) .te_fail("Invalid document envelope")
  .te_scalar(d$id, "id"); .te_scalar(d$title, "string"); schema <- .te_schema()
  for (key in c("theme", "typography", "editor")) { .te_record(d[[key]], schema[[key]]); if(!setequal(names(d[[key]]), names(schema[[key]]))) .te_fail("Incomplete configuration") }
  ids <- character(); targets <- character()
  walk <- function(n, role = "block") {
    if (!is.list(n) || anyDuplicated(names(n)) || is.null(n$type) || !is.character(n$type) || length(n$type) != 1L || is.null(schema$nodes[[n$type]]) || length(setdiff(names(n), c("type","attrs","content","marks","text")))) .te_fail("Invalid node")
    spec <- schema$nodes[[n$type]]; kind <- n$type
    inline <- isTRUE(spec$inline)
    if ((role == "block" && (inline || kind == "listItem")) || (role == "inline" && !inline) || (role == "text" && kind != "text") || (role == "listItem" && kind != "listItem")) .te_fail("Invalid child")
    attrs <- if(is.null(n$attrs)) list() else n$attrs
    .te_record(attrs, spec$attrs)
    if(!setequal(names(attrs),names(spec$attrs))) .te_fail("Incomplete node attributes")
    if ("id" %in% names(spec$attrs)) { .te_scalar(attrs$id, "id"); if(attrs$id %in% ids) .te_fail("Duplicate identity"); ids <<- c(ids, attrs$id) }
    if (kind == "citation") targets <<- c(targets, attrs$target)
    if (kind == "text") { .te_scalar(n$text, "string"); if(!nzchar(n$text)) .te_fail("Empty text") } else if(!is.null(n$text)) .te_fail("Unexpected text")
    for(m in n$marks) { if(kind != "text" || is.null(schema$marks[[m$type]]) || length(setdiff(names(m), c("type","attrs")))) .te_fail("Invalid mark"); .te_record(if(is.null(m$attrs)) list() else m$attrs, schema$marks[[m$type]]) }
    cs <- if(is.null(n$content)) list() else n$content
    if (!is.list(cs) || (spec$content == "none" && length(cs))) .te_fail("Invalid children")
    if (spec$content %in% c("block","listItem") && !length(cs)) .te_fail("Empty container")
    if (kind == "listItem" && !identical(cs[[1]]$type, "paragraph")) .te_fail("Invalid list item")
    if (kind == "metric" && (!is.character(attrs$value) || length(attrs$value)!=1L || !grepl("^[+-]?(?:[0-9]+(?:\\.[0-9]*)?|\\.[0-9]+)(?:[eE][+-]?[0-9]+)?$",attrs$value,perl=TRUE))) .te_fail("Invalid metric")
    for(c in cs) walk(c, spec$content)
  }
  if (!is.list(d$content) || !setequal(names(d$content), c("type","content")) || !identical(d$content$type,"doc") || !is.list(d$content$content) || !length(d$content$content)) .te_fail("Document requires blocks")
  for(n in d$content$content) walk(n)
  if (length(setdiff(targets,ids))) .te_fail("Unresolved citation")
  d
}
Text <- function(..., title = "Untitled", id = NULL, TypographyParams = NULL, EditorParams = NULL, ThemeParams = NULL) {
  .te_validate(list(format = "TextEngine", version = 1L, id = .te_id(id), title = title,
    theme = .te_config(if(is.null(ThemeParams)) TextEngine::ThemeParams() else ThemeParams, "ThemeParams"),
    typography = .te_config(if(is.null(TypographyParams)) TextEngine::TypographyParams() else TypographyParams, "TypographyParams"),
    editor = .te_config(if(is.null(EditorParams)) TextEngine::EditorParams() else EditorParams, "EditorParams"),
    content = list(type = "doc", content = unname(list(...)))))
}
Inspect <- function(document) {
  d <- .te_validate(document); nodes <- list()
  walk <- function(n) { if(!is.null(n$attrs$id)) nodes[[length(nodes)+1L]] <<- list(id=n$attrs$id,type=n$type); for(c in n$content) walk(c) }
  walk(d$content); list(id=d$id,title=d$title,nodes=nodes,document=d)
}
Update <- function(document, target, content = NULL, action = "replace", before = NULL) {
  d <- .te_validate(document); found <- FALSE; moved <- NULL
  # R copy-on-modify keeps the caller's document isolated.
  walk <- function(n) {
    out <- list()
    for(c in n$content) {
      if (identical(c$attrs$id, target)) {
        found <<- TRUE
        if(action == "replace") { if(!is.list(content)) .te_fail("replace requires a typed node"); x <- content; x$attrs$id <- target; out <- append(out,list(x)) }
        else if(action %in% c("before","after")) { if(is.null(content)) .te_fail("insert requires content"); out <- append(out, if(action=="before") list(content,c) else list(c,content)) }
        else if(action=="move") moved <<- c
        else if(action!="remove") .te_fail("Unsupported action")
      } else { if(!is.null(c$content)) c <- walk(c); out <- append(out,list(c)) }
    }
    n$content <- out; n
  }
  d$content <- walk(d$content)
  if(!found) .te_fail("Unknown target")
  if(action=="move") {
    if(is.null(before) || identical(before,target)) .te_fail("move requires a different destination")
    inserted <- FALSE
    put <- function(n) { out <- list(); for(c in n$content) { if(identical(c$attrs$id,before)) { out <- append(out,list(moved)); inserted <<- TRUE }; if(!is.null(c$content)) c <- put(c); out <- append(out,list(c)) }; n$content <- out; n }
    d$content <- put(d$content); if(!inserted) .te_fail("Unknown or descendant destination")
  }
  .te_validate(d)
}
.te_json <- function(x) as.character(jsonlite::toJSON(x, auto_unbox = TRUE, null = "null", na = "null", digits = NA, pretty = TRUE))
Save <- function(document, path) { d <- .te_validate(document); writeLines(enc2utf8(.te_json(d)),path,useBytes=TRUE); invisible(path) }
Open <- function(path) { value <- jsonlite::fromJSON(path,simplifyVector=FALSE); .te_validate(value) }
Export <- function(document, path) {
  d <- .te_validate(document)
  read <- function(name) paste(readLines(system.file("assets",name,package="TextEngine",mustWork=TRUE),encoding="UTF-8",warn=FALSE),collapse="\n")
  payload <- gsub("<",paste0(intToUtf8(92),"u003c"),.te_json(d),fixed=TRUE)
  title <- gsub("&","&amp;",d$title,fixed=TRUE); title <- gsub("<","&lt;",title,fixed=TRUE); title <- gsub(">","&gt;",title,fixed=TRUE)
  runtime <- gsub("</script","<\\/script",read("runtime.js"),fixed=TRUE)
  text <- paste0('<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>',title,'</title><style>',read("style.css"),'</style><div id="textengine"></div><script type="application/json" id="te-document">',payload,'</script><script>',runtime,'</script></html>')
  writeLines(enc2utf8(text),path,useBytes=TRUE); invisible(path)
}
Discover <- function(operation = NULL) {
  names <- c("Text","Paragraph","Heading","Span","Link","List","Quote","Equation","Code","Metric","Citation","Reference","Footnote","Disclosure","Placeholder","Image","StyleParams","TypographyParams","EditorParams","ThemeParams","Update","Inspect","Save","Open","Export")
  if(!is.null(operation) && !operation %in% names) .te_fail("Unknown operation")
  out <- lapply(if(is.null(operation)) names else operation,function(n) paste(deparse(args(getExportedValue("TextEngine",n))),collapse=" "))
  stats::setNames(out,if(is.null(operation)) names else operation)
}
