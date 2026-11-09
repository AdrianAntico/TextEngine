.te_fail <- function(message) stop(paste0("TEXTENGINE: ", message), call. = FALSE)
.te_id <- function(id = NULL) { if (is.null(id)) id <- basename(tempfile("n-")); .te_scalar(id, "id"); id }
# Installed package assets are immutable; parse once per namespace, not per node field.
.te_schema <- local({
  value <- NULL
  function() {
    if(is.null(value)) value <<- jsonlite::fromJSON(system.file("assets/schema.json", package = "TextEngine", mustWork = TRUE), simplifyVector = FALSE)
    value
  }
})
StyleParams <- function(show = TRUE, align = NULL, color = NULL, background = NULL, font_size = NULL, tooltip = NULL, font_family = "inherit", font_weight = NULL, letter_spacing = NULL, line_height = NULL, direction = "inherit", text_indent = 0, padding = 0L, border_width = 0L, border_color = NULL, radius = 0L, shadow = FALSE, gradient_start = NULL, gradient_end = NULL, offset_x = 0, offset_y = 0, gradient_text = FALSE, text_shadow = FALSE) structure(list(show = show, align = align, color = color, background = background, font_size = font_size, tooltip = tooltip, font_family = font_family, font_weight = font_weight, letter_spacing = letter_spacing, line_height = line_height, direction = direction, text_indent = text_indent, padding = padding, border_width = border_width, border_color = border_color, radius = radius, shadow = shadow, gradient_start = gradient_start, gradient_end = gradient_end, offset_x = offset_x, offset_y = offset_y, gradient_text = gradient_text, text_shadow = text_shadow), class = c("StyleParams", "list"))
FontAxisParams <- function(tag, value) structure(list(tag=tag,value=value),class=c("FontAxisParams","list"))
TypographyParams <- function(font_family = "serif", font_size = 18L, line_height = 1.75, max_width = 860L, font_weight = 400L, letter_spacing = 0, align = "left", direction = "auto", min_font_size = 16L, fluid = FALSE, FontAxisParams = list()) structure(list(font_family = font_family, font_size = font_size, line_height = line_height, max_width = max_width, font_weight = font_weight, letter_spacing = letter_spacing, align = align, direction = direction, min_font_size = min_font_size, fluid = fluid, FontAxisParams = lapply(FontAxisParams,function(a) .te_config(a,"FontAxisParams"))), class = c("TypographyParams", "list"))
EditorParams <- function(editable = FALSE, toolbar = FALSE, inspector = FALSE) structure(list(editable = editable, toolbar = toolbar, inspector = inspector), class = c("EditorParams", "list"))
AnimationParams <- function(enabled = FALSE, effect = "fade", duration = 700L, delay = 0L, iterations = 1L, on_update = FALSE) structure(list(enabled = enabled, effect = effect, duration = duration, delay = delay, iterations = iterations, on_update = on_update), class = c("AnimationParams", "list"))
ThemeParams <- function(mode = "paper", accent = NULL) structure(list(mode = mode, accent = accent), class = c("ThemeParams", "list"))
.te_config <- function(value, kind) { if (!inherits(value, kind)) .te_fail(paste("Use", kind, "with named arguments")); unclass(value) }
.te_record <- function(value, spec) {
  if (!is.list(value) || anyDuplicated(names(value)) || length(setdiff(names(value), names(spec)))) .te_fail("Unknown or malformed configuration")
  for (key in names(value)) .te_scalar(value[[key]], spec[[key]])
  if(identical(spec,.te_schema()$style)) {
    if(xor(!is.null(value$gradient_start),!is.null(value$gradient_end))) .te_fail("Supply both gradient colors")
    if(isTRUE(value$gradient_text) && is.null(value$gradient_start)) .te_fail("Text gradient requires both colors")
  }
  if(identical(spec,.te_schema()$typography) && isTRUE(value$fluid) && value$min_font_size>value$font_size) .te_fail("Minimum font size exceeds maximum")
}
.te_scalar <- function(v, type) {
  if (startsWith(type, "nullable")) { if (is.null(v)) return(invisible(TRUE)); type <- switch(type, nullableColor = "color", nullableString = "string", nullableSize = "size", nullableAlign="align", nullableWeight="weight", nullableSpacing="spacing", nullableLineheight="lineheight") }
  scalar <- length(v) == 1L && !is.na(v) && !is.list(v)
  ok <- FALSE
  if (type == "string") ok <- scalar && is.character(v)
  else if (type == "id") ok <- scalar && is.character(v) && grepl("^[A-Za-z][A-Za-z0-9_-]{0,95}\\z", v, perl=TRUE)
  else if (type == "imageUrl" && scalar && is.character(v) && grepl("^data:image/(png|jpeg|webp|gif);base64,[A-Za-z0-9+/]+={0,2}$",v)) ok <- TRUE
  else if (type %in% c("url", "imageUrl")) ok <- scalar && is.character(v) && grepl("^(https?://[^[:space:]<>\"[:cntrl:]]+|mailto:[^[:space:]<>\"[:cntrl:]]+|#[A-Za-z][A-Za-z0-9_-]*)$", v, ignore.case = TRUE) && (type != "imageUrl" || startsWith(v, "https://"))
  else if (type == "color") ok <- scalar && is.character(v) && grepl("^#[0-9a-fA-F]{6}\\z", v, perl=TRUE)
  else if (type == "boolean") ok <- scalar && is.logical(v)
  else if (type %in% c("level", "size", "positive", "width", "lineheight")) {
    bounds <- switch(type, level = c(1, 6), size = c(1, 240), positive = c(1, 1000000), width = c(1, 4000), lineheight = c(0.8, 4))
    ok <- scalar && is.numeric(v) && is.finite(v) && v >= bounds[1] && v <= bounds[2] && (type == "lineheight" || v == trunc(v))
  } else if (type == "align") ok <- scalar && v %in% c("left", "center", "right", "justify")
  else if (type == "mode") ok <- scalar && v %in% c("paper", "ink")
  else if (type == "font") ok <- scalar && is.character(v) && grepl("^[A-Za-z0-9 ,_'-]{1,120}\\z", v, perl=TRUE)
  else if(type == "fontAxes") {
    if(!is.list(v)) .te_fail("Use FontAxisParams sequence")
    for(a in v) { .te_record(a,.te_schema()$fontAxis); if(!setequal(names(a),c("tag","value"))) .te_fail("Incomplete font axis") }
    if(anyDuplicated(vapply(v,function(a)a$tag,character(1)))) .te_fail("Duplicate font axis")
    return(invisible(TRUE))
  }
  else if(type == "axisTag") ok <- scalar && is.character(v) && grepl("^[A-Za-z0-9]{4}$",v)
  else if(type == "axisValue") ok <- scalar && is.numeric(v) && is.finite(v)
  else if (type == "direction") ok <- scalar && v %in% c("auto","ltr","rtl","inherit")
  else if (type == "effect") ok <- scalar && v %in% c("fade","rise","reveal")
  else if (type %in% c("weight","spacing","space","duration")) {
    bounds <- switch(type,weight=c(100,900),spacing=c(-100,100),space=c(0,120),duration=c(0,60000))
    ok <- scalar && is.numeric(v) && is.finite(v) && v>=bounds[1] && v<=bounds[2]
  }
  else if (type == "listType") ok <- is.null(v) || (scalar && v %in% c("1","a","A","i","I"))
  else if (type == "target") ok <- is.null(v) || (scalar && v %in% c("_blank", "_self"))
  else if (type == "language") ok <- is.null(v) || (scalar && v %in% c("plaintext", "python", "r", "javascript", "json", "sql", "bash"))
  else if (type == "style") { .te_record(v, .te_schema()$style); if(!setequal(names(v),names(.te_schema()$style))) .te_fail("Incomplete StyleParams"); return(invisible(TRUE)) }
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
Span <- function(text, bold = FALSE, italic = FALSE, underline = FALSE, strike = FALSE, code = FALSE, superscript = FALSE, subscript = FALSE, StyleParams = NULL) {
  .te_scalar(text, "string"); if(isTRUE(superscript) && isTRUE(subscript)) .te_fail("Choose superscript or subscript"); marks <- list()
  flags <- list(bold = bold, italic = italic, underline = underline, strike = strike, code = code, superscript = superscript, subscript = subscript)
  for (key in names(flags)) { .te_scalar(flags[[key]], "boolean"); if(flags[[key]]) marks <- append(marks, list(list(type = key))) }
  if (!is.null(StyleParams)) marks <- append(marks, list(list(type = "spanStyle", attrs = list(style = .te_config(StyleParams, "StyleParams")))))
  node <- list(type = "text", text = text); if (length(marks)) node$marks <- marks
  node
}
Link <- function(text, href, StyleParams = NULL) { .te_scalar(href, "url"); n <- Span(text,StyleParams=StyleParams); n$marks <- append(n$marks,list(list(type = "link", attrs = list(href = href, target = if(startsWith(href,"#")) "_self" else "_blank", rel = "noopener noreferrer")))); n }
Paragraph <- function(content = "", id = NULL, StyleParams = NULL) .te_node("paragraph", .te_inline(content), id, if(is.null(StyleParams)) TextEngine::StyleParams() else StyleParams)
Break <- function() list(type="hardBreak")
Rule <- function(id = NULL, StyleParams = NULL) .te_node("horizontalRule",id=id,style=if(is.null(StyleParams)) TextEngine::StyleParams() else StyleParams)
Heading <- function(content, level = 2L, id = NULL, StyleParams = NULL) .te_node("heading", .te_inline(content), id, if(is.null(StyleParams)) TextEngine::StyleParams() else StyleParams, list(level = level))
Quote <- function(content, id = NULL, StyleParams = NULL) .te_node("blockquote", content, id, if(is.null(StyleParams)) TextEngine::StyleParams() else StyleParams)
List <- function(items, ordered = FALSE, start = 1L, type = NULL, id = NULL, StyleParams = NULL) {
  .te_scalar(ordered, "boolean")
  if(!ordered && (!is.null(type) || start!=1L)) .te_fail("Numbering requires an ordered list")
  .te_scalar(type,"listType")
  children <- lapply(items, function(x) .te_node("listItem", if(is.character(x)) list(Paragraph(x)) else x))
  .te_node(if(ordered) "orderedList" else "bulletList", children, id, if(is.null(StyleParams)) TextEngine::StyleParams() else StyleParams, if(ordered) list(start = start, type = type) else list())
}
Equation <- function(latex, inline = FALSE, id = NULL, StyleParams = NULL) {
  .te_scalar(inline,"boolean"); .te_node(if(inline) "inlineMath" else "blockMath",id=id,style=if(is.null(StyleParams)) TextEngine::StyleParams() else StyleParams,attrs=list(latex=latex))
}
Code <- function(text, language = "plaintext", id = NULL, StyleParams = NULL) .te_node("codeBlock",.te_inline(text),id,if(is.null(StyleParams)) TextEngine::StyleParams() else StyleParams,attrs=list(language=language))

Metric <- function(label, value, unit = "", uncertainty = "", source = "", id = NULL, StyleParams = NULL) {
  if (!is.character(value) || length(value) != 1L || is.na(value) || !grepl("^[+-]?(?:[0-9]+(?:\\.[0-9]*)?|\\.[0-9]+)(?:[eE][+-]?[0-9]+)?\\z", value, perl = TRUE)) .te_fail("Metric value must be exact decimal text")
  .te_node("metric", id = id, style = if(is.null(StyleParams)) TextEngine::StyleParams() else StyleParams, attrs = list(label = label, value = value, unit = unit, uncertainty = uncertainty, source = source))
}
Citation <- function(target, label) list(type = "citation", attrs = list(target = target, label = label))
Reference <- function(label, content, href, id = NULL, StyleParams = NULL) .te_node("reference", .te_inline(content), id, style = if(is.null(StyleParams)) TextEngine::StyleParams() else StyleParams, attrs = list(label = label, href = href))
Footnote <- function(label, content, id = NULL, StyleParams = NULL) .te_node("footnote", .te_inline(content), id, style = if(is.null(StyleParams)) TextEngine::StyleParams() else StyleParams, attrs = list(label = label))
Disclosure <- function(summary, content, open = FALSE, id = NULL, StyleParams = NULL) .te_node("disclosure", content, id, style = if(is.null(StyleParams)) TextEngine::StyleParams() else StyleParams, attrs = list(summary = summary, open = open))
Image <- function(src, alt, caption = "", id = NULL, StyleParams = NULL) .te_node("image", id = id, style = if(is.null(StyleParams)) TextEngine::StyleParams() else StyleParams, attrs = list(src = src, alt = alt, caption = caption))
.te_no_duplicates <- function(x) {
  if(is.list(x)) { if(anyDuplicated(names(x))) .te_fail("Duplicate object key"); for(v in x) .te_no_duplicates(v) }
  invisible(TRUE)
}
.te_validate <- function(d) {
  .te_no_duplicates(d)
  expected <- c("format", "version", "id", "title", "theme", "typography", "editor", "style", "animation", "content")
  if (!is.list(d) || anyDuplicated(names(d)) || !setequal(names(d), expected) || !identical(d$format, "TextEngine") || (!is.numeric(d$version) || length(d$version)!=1L || !identical(as.numeric(d$version), 3))) .te_fail("Invalid document envelope")
  .te_scalar(d$id, "id"); .te_scalar(d$title, "string"); schema <- .te_schema()
  for (key in c("theme", "typography", "editor", "style", "animation")) { .te_record(d[[key]], schema[[key]]); if(!setequal(names(d[[key]]), names(schema[[key]]))) .te_fail("Incomplete configuration") }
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
    if(!is.null(n$marks) && !is.list(n$marks)) .te_fail("Invalid text marks")
    for(m in n$marks) {
      if(kind != "text" || !is.list(m) || !is.character(m$type) || length(m$type)!=1L || is.null(schema$marks[[m$type]]) || length(setdiff(names(m), c("type","attrs")))) .te_fail("Invalid mark")
      .te_record(if(is.null(m$attrs)) list() else m$attrs, schema$marks[[m$type]])
      required <- switch(m$type,link="href",spanStyle="style",character())
      if(length(setdiff(required,names(m$attrs)))) .te_fail("Incomplete text mark")
    }
    cs <- if(is.null(n$content)) list() else n$content
    if (!is.list(cs) || (spec$content == "none" && length(cs))) .te_fail("Invalid children")
    if (spec$content %in% c("block","listItem") && !length(cs)) .te_fail("Empty container")
    if (kind == "listItem" && !identical(cs[[1]]$type, "paragraph")) .te_fail("Invalid list item")
    if (kind == "metric" && (!is.character(attrs$value) || length(attrs$value)!=1L || !grepl("^[+-]?(?:[0-9]+(?:\\.[0-9]*)?|\\.[0-9]+)(?:[eE][+-]?[0-9]+)?\\z",attrs$value,perl=TRUE))) .te_fail("Invalid metric")
    for(c in cs) walk(c, spec$content)
  }
  if (!is.list(d$content) || !setequal(names(d$content), c("type","content")) || !identical(d$content$type,"doc") || !is.list(d$content$content) || !length(d$content$content)) .te_fail("Document requires blocks")
  for(n in d$content$content) walk(n)
  if (length(setdiff(targets,ids))) .te_fail("Unresolved citation")
  d
}
Text <- function(..., title = "Text component", id = NULL, TypographyParams = NULL, EditorParams = NULL, ThemeParams = NULL, StyleParams = NULL, AnimationParams = NULL) {
  blocks <- list(); inlines <- list()
  flush <- function() { if(length(inlines)) { blocks[[length(blocks)+1L]] <<- Paragraph(inlines); inlines <<- list() } }
  schema <- .te_schema()
  for(item in list(...)) {
    if(is.character(item)) inlines <- c(inlines,.te_inline(item))
    else if(isTRUE(schema$nodes[[item$type]]$inline)) inlines <- append(inlines,list(item))
    else { flush(); blocks <- append(blocks,list(item)) }
  }
  flush(); if(!length(blocks)) blocks <- list(Paragraph(""))
  .te_validate(list(format="TextEngine",version=3L,id=.te_id(id),title=title,
    theme=.te_config(if(is.null(ThemeParams)) TextEngine::ThemeParams() else ThemeParams,"ThemeParams"),
    typography=.te_config(if(is.null(TypographyParams)) TextEngine::TypographyParams() else TypographyParams,"TypographyParams"),
    editor=.te_config(if(is.null(EditorParams)) TextEngine::EditorParams() else EditorParams,"EditorParams"),
    style=.te_config(if(is.null(StyleParams)) TextEngine::StyleParams() else StyleParams,"StyleParams"),
    animation=.te_config(if(is.null(AnimationParams)) TextEngine::AnimationParams() else AnimationParams,"AnimationParams"),
    content=list(type="doc",content=blocks)))
}

Inspect <- function(document) {
  d <- .te_validate(document); nodes <- list()
  walk <- function(n) { if(!is.null(n$attrs$id)) nodes[[length(nodes)+1L]] <<- list(id=n$attrs$id,type=n$type); for(c in n$content) walk(c) }
  walk(d$content); list(id=d$id,title=d$title,nodes=nodes,document=d)
}
Update <- function(document, target = NULL, content = NULL, action = "replace", before = NULL, TypographyParams = NULL, EditorParams = NULL, ThemeParams = NULL, StyleParams = NULL, AnimationParams = NULL) {
  d <- .te_validate(document)
  values <- list(typography=TypographyParams,editor=EditorParams,theme=ThemeParams,style=StyleParams,animation=AnimationParams)
  kinds <- c(typography="TypographyParams",editor="EditorParams",theme="ThemeParams",style="StyleParams",animation="AnimationParams")
  present <- names(values)[!vapply(values,is.null,logical(1))]
  if(is.null(target)) {
    if(!length(present)) .te_fail("Specify a target or named Params")
    if(!is.null(content) || action!="replace" || !is.null(before)) .te_fail("Configuration cannot contain node actions")
    for(k in present) d[[k]] <- .te_config(values[[k]], kinds[[k]])
    return(.te_validate(d))
  }
  if(length(present)) .te_fail("Configure component separately from a node operation")
  .te_scalar(target,"id"); .te_scalar(action,"string")
  if(!action %in% c("replace","before","after","remove","move")) .te_fail("Unsupported action")
  if(!is.null(before) && action!="move") .te_fail("before applies only to move")
  if(!is.null(content) && action %in% c("remove","move")) .te_fail("remove/move cannot contain replacement content")
  found <- FALSE; moved <- NULL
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
Open <- function(source) { if(is.list(source)) return(.te_validate(source)); value <- jsonlite::fromJSON(source,simplifyVector=FALSE); .te_validate(value) }
Assets <- function() {
  read <- function(name) paste(readLines(system.file("assets",name,package="TextEngine",mustWork=TRUE),encoding="UTF-8",warn=FALSE),collapse="\n")
  runtime <- gsub("</script","<\\\\/script",read("runtime.js"),fixed=TRUE)
  htmltools::HTML(paste0('<style data-textengine-assets="style">',read("style.css"),'</style><script data-textengine-assets="runtime">',runtime,'</script>'))
}
Render <- function(document, assets = TRUE) {
  .te_scalar(assets,"boolean"); d <- .te_validate(document)
  payload <- gsub("<",paste0(intToUtf8(92),"u003c"),.te_json(d),fixed=TRUE)
  bootstrap <- "(()=>{const w=document.currentScript.closest('.textengine-embed');if(!globalThis.TextEngineRuntime)throw Error('TEXTENGINE: Load Assets() once before shared fragments');TextEngineRuntime.mount(w.querySelector('[data-te-mount]'),TextEngineRuntime.parseJSON(w.querySelector('[data-te-value]').textContent));})();"
  htmltools::HTML(paste0('<div class="textengine-embed">',if(assets) Assets() else "",'<div data-te-mount></div><script type="application/json" data-te-value>',payload,'</script><script>',bootstrap,'</script></div>'))
}

Export <- function(document, path) {
  d <- .te_validate(document)
  title <- htmltools::htmlEscape(d$title)
  text <- paste0('<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>',title,'</title><body>',Render(d),'</body></html>')
  writeLines(enc2utf8(text),path,useBytes=TRUE); invisible(path)
}

Discover <- function(operation = NULL) {
  names <- c("Text","Paragraph","Break","Rule","Heading","Span","Link","List","Quote","Equation","Code","Metric","Citation","Reference","Footnote","Disclosure","Image","StyleParams","TypographyParams","FontAxisParams","EditorParams","ThemeParams","AnimationParams","Assets","Render","Update","Inspect","Save","Open","Export")
  if(!is.null(operation) && !operation %in% names) .te_fail("Unknown operation")
  out <- lapply(if(is.null(operation)) names else operation,function(n) paste(deparse(args(getExportedValue("TextEngine",n))),collapse=" "))
  stats::setNames(out,if(is.null(operation)) names else operation)
}
