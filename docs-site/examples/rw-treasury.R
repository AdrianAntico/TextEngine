args <- commandArgs(trailingOnly = FALSE)
match <- grep("^--file=", args, value = TRUE)
here <- dirname(normalizePath(sub("^--file=", "", match[[1]])))
read_rows <- function(name) {
  utils::read.csv(file.path(here, "..", "real-world-gallery", "data", name), colClasses = "character")
}

library(TextEngine)
rows <- read_rows("treasury.csv")
last <- rows[nrow(rows), ]
note <- Text(
  Heading(paste0("Treasury yields, ", last$date)),
  Metric(label = "Two-year", value = last$dgs2, unit = "percent", source = last$date),
  Metric(label = "Ten-year", value = last$dgs10, unit = "percent", source = last$date),
  Paragraph(paste0("The spread is ", last$spread, " percentage points, the ten-year print minus the two-year print.")),
  title = paste0("Treasury yields, ", last$date),
  ThemeParams = ThemeParams(mode = "paper")
)
Export(note, "rw-treasury.html")
