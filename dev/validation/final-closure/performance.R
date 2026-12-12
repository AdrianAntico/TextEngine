library(TextEngine)
out <- commandArgs(trailingOnly=TRUE)[1]
d <- do.call(Text,c(lapply(1:20,function(i)Paragraph(paste("Node",i),id=paste0("p",i))),list(Metric("Exact","1.0000000000000002",unit="m",uncertainty="supplied",source="owner",id="exact"),Metric("Zero","-0",id="zero"),id="performance")))
before <- d; start <- proc.time()[[3]]
for(i in 1:200)d <- Update(d,"p10",Paragraph(paste("Update",i)))
seconds <- proc.time()[[3]]-start
stopifnot(identical(d$id,before$id),identical(d$content$content[-10],before$content$content[-10]))
Save(d,file.path(out,"r-performance.json")); restored <- Open(file.path(out,"r-performance.json"))
stopifnot(isTRUE(all.equal(restored,d,tolerance=0)))
Save(restored,file.path(out,"r-performance-restored.json"))
read <- function(path)readBin(path,"raw",file.info(path)$size)
stopifnot(identical(read(file.path(out,"r-performance.json")),read(file.path(out,"r-performance-restored.json"))))
cat("R 200 retained updates / 22 nodes seconds:",seconds,"; unrelated exact; Save/Open exact\n")
