library(TextEngine)
args <- commandArgs(trailingOnly=TRUE); out <- args[1]
d <- Open(file.path(out,"capabilities.json"))
stopifnot(identical(Open(d),d))
Save(d,file.path(out,"capabilities-r-reopened.json"))
Export(d,file.path(out,"capabilities-r-reopened.html"))
fresh <- Text(
  Paragraph(list(Span("Inline "),Equation("x^2",inline=TRUE,id="inline-edit",StyleParams=StyleParams(color="#087e8b"))),id="p"),
  Equation("\\frac{x}{y}",id="block-edit"),
  List(list("One","Two"),ordered=TRUE,type="A"),
  Quote(list(Paragraph("Authored scope."))),
  Code(text = "x = 1",StyleParams=StyleParams(tooltip="Code")),
  Image(src = readLines(file.path(out,"image-uri.txt"),warn=FALSE),alt = "Two pixels",StyleParams=StyleParams(tooltip="Image")),
  EditorParams=EditorParams(editable=TRUE,toolbar=TRUE,inspector=TRUE),
  id="r-content",title="R content"
)
Export(fresh,file.path(out,"r-authored-content.html"))
Save(fresh,file.path(out,"r-authored-content.json"))
