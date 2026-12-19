args <- commandArgs(trailingOnly = FALSE)
match <- grep("^--file=", args, value = TRUE)
here <- dirname(normalizePath(sub("^--file=", "", match[[1]])))
read_rows <- function(name) {
  utils::read.csv(file.path(here, "..", "real-world-gallery", "data", name), colClasses = "character")
}

library(TextEngine)
rows <- read_rows("cpi.csv")
last <- rows[nrow(rows), ]
note <- Text(
  Heading(paste0("Consumer prices, ", last$date)),
  Metric(label = "Consumer price index", value = last$index, unit = "1982-84 = 100", source = last$date),
  Paragraph("The index is the published level for that month."),
  title = paste0("Consumer prices, ", last$date),
  ThemeParams = ThemeParams(mode = "paper")
)
Export(note, "rw-prices.html")
