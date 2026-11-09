library(TextEngine)
out <- commandArgs(trailingOnly=TRUE)[1]
for(n in c("atmosphere.json","atmosphere-r.json","python-browser.json","r-browser.json","r-contract.json")) {
  d <- Open(file.path(out,n))
  stopifnot(identical(Filter(function(x) identical(x$type,"metric"),d$content$content)[[1]]$attrs$value,if(n=="r-contract.json") "1.0000000000000002" else "422.80"))
  Save(d,file.path(out,paste0("r-roundtrip-",n)))
}
cat("R cross-language document roundtrips: 5\n")
