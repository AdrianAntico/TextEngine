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
check(identical(Text("A")$content$content[[1]]$content[[1]]$text,"A"))
check(length(Text("")$content$content[[1]]$content)==0L)
check(identical(Text(Span("2",superscript=TRUE))$content$content[[1]]$content[[1]]$marks[[1]]$type,"superscript"))
refuses(Span("x",superscript=TRUE,subscript=TRUE))
u <- Update(d,TypographyParams=TypographyParams(font_size=36,fluid=TRUE,FontAxisParams=list(FontAxisParams("wght",650))),StyleParams=StyleParams(padding=20),AnimationParams=AnimationParams(enabled=TRUE))
check(identical(u$content,d$content)); check(identical(u$id,d$id))
check(grepl("data-te-mount",Render(u),fixed=TRUE)); check(!grepl("<html",strsplit(Render(u),"<script",fixed=TRUE)[[1]][1],fixed=TRUE))
Save(u,file.path(out,"r-new.json"));check(isTRUE(all.equal(Open(file.path(out,"r-new.json")),u,check.attributes=FALSE)))
refuses(Text("x",TypographyParams=TypographyParams(font_family="x; background:red")))
refuses(Text("x",TypographyParams=TypographyParams(FontAxisParams=list(list(tag="wght",value=650)))))
refuses(Text("x",TypographyParams=TypographyParams(FontAxisParams=list(FontAxisParams("wght",1),FontAxisParams("wght",2)))))
refuses(Text("x",AnimationParams=AnimationParams(effect="execute")))
refuses(Update(d,content=Paragraph("bad"),ThemeParams=ThemeParams(mode="ink")))
check(!"Placeholder" %in% names(Discover()))
cat("R component contract total:",checks,"\n")

style <- StyleParams(color="#087e8b",tooltip="Scope")
eq <- Equation("x",inline=TRUE,id="inline",StyleParams=style)
d2 <- Text(Paragraph(list(Span("A"),eq),id="p"))
check(identical(eq$attrs$id,"inline"))
check(identical(Update(d2,"inline",Equation("y",inline=TRUE))$content$content[[1]]$content[[2]]$attrs$id,"inline"))
check(identical(Open(d2),d2))
check(nchar(Render(d2,assets=FALSE))<5000)
check(grepl('data-textengine-assets="runtime"',Assets(),fixed=TRUE))
check(length(Link("source","https://example.org",StyleParams=style)$marks)==2L)
check(identical(List(list("a"),ordered=TRUE,type="A")$attrs$type,"A"))
refuses(List(list("a"),type="A"))
refuses(Text("x",StyleParams=StyleParams(gradient_start="#123456")))
refuses(Text("x",StyleParams=StyleParams(gradient_text=TRUE)))
refuses(Text("x",TypographyParams=TypographyParams(fluid=TRUE,min_font_size=40,font_size=18)))
cat("Final R API checks:",checks,"\n")

breaks <- Text(Paragraph(list(Span("First"),Break(),Span("Second"))),Rule(id="rule"))
check(identical(breaks$content$content[[1]]$content[[2]]$type,"hardBreak"))
check(identical(Update(breaks,"rule",Rule())$content$content[[2]]$attrs$id,"rule"))
cat("R final contract total:",checks,"\n")

items <- List(c("1.00", "", "A & B"))$content
children <- lapply(items, function(item) item$content[[1]])
stopifnot(length(unique(vapply(c(items,children),function(x) x$attrs$id,""))) == 6L,
          identical(children[[2]]$content,list()),
          identical(children[[1]]$content,Paragraph("1.00")$content))
children[[1]]$attrs$style$color <- "#0099ff"
stopifnot(is.null(items[[1]]$attrs$style$color),is.null(children[[2]]$attrs$style$color),
          is.null(Paragraph("fresh")$attrs$style$color))
