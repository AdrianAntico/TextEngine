library(TextEngine)
checks <- 0L
check <- function(x) {stopifnot(isTRUE(x));checks <<- checks+1L}
refuses <- function(expr) {error <- tryCatch({force(expr);NULL},error=function(e)conditionMessage(e));check(!is.null(error) && startsWith(error,"TEXTENGINE:"))}
d <- Text(Paragraph("a",id="a"),Paragraph("b",id="b"))
refuses(Update(d,"a",Paragraph("ignored"),action="remove"))
refuses(Update(d,"a",Paragraph("ignored"),action="move",before="b"))
refuses(Update(d,"a",Paragraph("next"),before="b"))
refuses(Text(Paragraph(list(list(type="text",text="x",marks=list(list(type="link",attrs=list())))))))
refuses(Text(Paragraph(list(list(type="text",text="x",marks=list(list(type="spanStyle",attrs=list())))))))
refuses(Metric("x",intToUtf8(1633)))
refuses(Metric("x",paste0("1",intToUtf8(10))))
x <- Text(Disclosure("Scope",list(Paragraph("a",id="nested"),Metric("Exact","9007199254740993.0000000000000001",unit="mV",uncertainty="supplied",source="owner",id="exact")),id="section"),Metric("Zero","-0",id="zero"))
y <- Update(x,"nested",Paragraph(list(Span("Revised",bold=TRUE))))
check(identical(x$content$content[[1]]$content[[2]],y$content$content[[1]]$content[[2]]))
check(identical(y$content$content[[1]]$content[[1]]$attrs$id,"nested"))
check(identical(y$content$content[[2]]$attrs$value,"-0"))
# The cached asset remains protected by ordinary R copy-on-modify.
a <- getFromNamespace(".te_schema","TextEngine")();a$style$color <- "string"
refuses(Text("x",StyleParams=StyleParams(color="red")))
check(identical(Text(Link("source","https://example.org"))$content$content[[1]]$content[[1]]$marks[[1]]$attrs$href,"https://example.org"))
for(font in c("'Times New Roman'","Source-Sans","Arial,sans-serif")) check(identical(Text("x",TypographyParams=TypographyParams(font_family=font))$typography$font_family,font))
refuses(Text("x",TypographyParams=TypographyParams(font_family=paste0("Font",intToUtf8(92),"Name"))))
refuses(Text("x",id=paste0("a",intToUtf8(10))))
refuses(Text("x",StyleParams=StyleParams(color=paste0("#123456",intToUtf8(10)))))
refuses(Text("x",TypographyParams=TypographyParams(font_family=paste0("Arial",intToUtf8(10)))))
cat("Final closure R checks:",checks,"\n")
