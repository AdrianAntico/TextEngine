library(TextEngine)
out <- commandArgs(trailingOnly=TRUE)[1]
if(is.na(out)) out <- tempfile("textengine-contract-")
dir.create(out,recursive=TRUE,showWarnings=FALSE)
checks <- 0L
check <- function(x) { stopifnot(isTRUE(x)); checks <<- checks+1L }
refuses <- function(expr) check(inherits(tryCatch(force(expr),error=function(e)e),"error"))
d <- Text(
  Heading("Observation",level=1L,id="h"),
  Paragraph(list(Span("Exact ",bold=TRUE),Link("source","https://example.org"),Citation("ref","[1]")),id="p"),
  Metric("Supply","1.0000000000000002",unit="m",id="m"),
  Metric("Signed zero","-0",id="z"),
  Equation("\\frac{x}{y}",id="eq"),
  Disclosure("Methods",list(Code('x = "1.0000000000000002"',language="r",id="code")),id="details"),
  Reference("[1]","Source statement","https://example.org",id="ref"),id="doc")
Save(d,file.path(out,"r-contract.json"))
check(isTRUE(all.equal(Open(file.path(out,"r-contract.json")),d,check.attributes=FALSE)))
u <- Update(d,"p",Paragraph("Edited"))
check(identical(u$content$content[[2]]$attrs$id,"p"))
check(identical(d$content$content[[2]]$content[[1]]$text,"Exact "))
check(identical(u$content$content[3:7],d$content$content[3:7]))
u <- Update(d,"p",Paragraph("Inserted",id="new"),action="after")
u <- Update(u,"new",action="move",before="h")
check(identical(u$content$content[[1]]$attrs$id,"new"))
u <- Update(u,"new",action="remove")
check(identical(u,d))
refuses(Update(d,"details",action="move",before="code"))
refuses(Update(d,"unknown",Paragraph("bad")))
refuses(Text(Paragraph("x"),ThemeParams=list(mode="paper")))
refuses(Metric("value",0.5))
refuses(ThemeParams(unknown=TRUE))
bad <- d; bad$content$content[[3]]$attrs$value <- 1.0000000000000002; refuses(Save(bad,file.path(out,"bad.json")))
check(!file.exists(file.path(out,"bad.json")))
bad <- d; bad$content$content[[3]]$attrs$label <- NULL; refuses(Save(bad,file.path(out,"bad.json")))
bad <- d; bad$content$content[[2]]$content[[2]]$marks[[1]]$attrs$href <- "javascript:alert(1)"; refuses(Save(bad,file.path(out,"bad.json")))
check(grepl("font_family",Discover("TypographyParams")[[1]],fixed=TRUE))
Export(Text(Paragraph("</script><script>window.evil=1</script>",id="p"),id="escape"),file.path(out,"r-escape.html"))
Save(d,file.path(out,"r-contract.json"))
writeLines('{"format":"TextEngine","format":"bad"}',file.path(out,"duplicate.json"))
refuses(Open(file.path(out,"duplicate.json")))
cat("R focused contract checks:",checks,"\n")
