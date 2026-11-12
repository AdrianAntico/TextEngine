# R witness for slides/1. Argument validation is native. The writer is Python.
library(TextEngine)
out <- commandArgs(trailingOnly = TRUE)[1]
if (is.na(out) || !nzchar(out)) out <- tempfile("textengine-slides-")
dir.create(out, recursive = TRUE, showWarnings = FALSE)
component <- commandArgs(trailingOnly = TRUE)[2]
picture <- commandArgs(trailingOnly = TRUE)[3]
checks <- 0L
check <- function(x) { stopifnot(isTRUE(x)); checks <<- checks + 1L }
refuses <- function(expr) check(inherits(tryCatch(force(expr), error = function(e) e), "error"))

check("AddToSlide" %in% names(Discover()))
check("PptxFrameParams" %in% names(Discover()))
check("SlideExportParams" %in% names(Discover()))
check("SlideTargetParams" %in% names(Discover()))
check(grepl("format", Discover("Export")[[1]], fixed = TRUE))

refuses(PptxFrameParams(1.5, 0L, 10L, 10L))
refuses(PptxFrameParams(TRUE, 0L, 10L, 10L))
refuses(PptxFrameParams(-1L, 0L, 10L, 10L))
refuses(PptxFrameParams(0L, 0L, 0L, 10L))
refuses(SlideExportParams(fallback = "shrink"))
refuses(SlideExportParams(title = 1L))
refuses(SlideTargetParams("deck.bin", 0L))
refuses(SlideTargetParams("deck.pptx", -1L))
refuses(Export(Text(Paragraph("x", id = "p"), id = "html"), file.path(out, "note.html"), PptxFrameParams = PptxFrameParams(0L, 0L, 10L, 10L)))

note <- Text(
  Paragraph(list(Span("Alpha ", bold = TRUE), Span("Beta", italic = TRUE)), id = "p"),
  Metric("Supply", "1.0000000000000002", unit = "m", uncertainty = "0.01", source = "owner", id = "m"),
  Metric("Signed zero", "-0", id = "z"),
  id = "doc", title = "Observation note"
)
html <- file.path(out, "note.html")
Export(note, html)
html_text <- paste(readLines(html, warn = FALSE), collapse = "\n")
check(grepl("1.0000000000000002", html_text, fixed = TRUE))
check(grepl('"-0"', html_text, fixed = TRUE))

deck <- file.path(out, "note.pptx")
manifest <- Export(note, deck)
check(identical(manifest$contract, "slides/1"))
check(identical(manifest$engine, "TextEngine"))
check(identical(manifest$executor, "python"))
check(identical(manifest$component_id, "doc"))
check(identical(manifest$values, "ignored"))
check(manifest$numeric$exact_values == 2)
check(manifest$numeric$signed_zero == 1)
check(manifest$numeric$missing == 0)
names <- vapply(manifest$objects, function(obj) obj$name, character(1))
check("TextEngine:doc:paragraph:p" %in% names)
check("TextEngine:doc:metric:m" %in% names)
check("TextEngine:doc:metric:z" %in% names)
values <- vapply(manifest$objects, function(obj) if (is.null(obj$value)) "" else obj$value, character(1))
check("1.0000000000000002" %in% values)
check("-0" %in% values)
check(file.exists(file.path(out, "note.slides.json")))
added <- AddToSlide(note, SlideTargetParams(deck, 0L), PptxFrameParams(200000L, 200000L, 9000000L, 4000000L))
check(identical(added$executor, "python"))
check(identical(added$slide_index, 0L) || added$slide_index == 0)

if (!is.na(component) && nzchar(component)) {
  saved <- Open(component)
  options <- if (!is.na(picture) && nzchar(picture)) SlideExportParams(picture = picture) else SlideExportParams()
  compared <- Export(saved, file.path(out, "from-file.pptx"), format = "pptx", SlideExportParams = options)
  jsonlite::write_json(compared, file.path(out, "r-manifest.json"), auto_unbox = TRUE, null = "null", digits = NA)
  check(identical(compared$executor, "python"))
}

cat("R slides witness checks:", checks, "\n")
