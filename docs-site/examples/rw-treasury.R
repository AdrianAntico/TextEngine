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
  Metric("Two-year", last$dgs2, unit = "percent", source = last$date),
  Metric("Ten-year", last$dgs10, unit = "percent", source = last$date),
  Paragraph(paste0("The spread in the snapshot is ", last$spread, " percentage points. It is the ten-year print minus the two-year print, calculated while the snapshot was built.")),
  title = paste0("Treasury yields, ", last$date),
  ThemeParams = ThemeParams(mode = "paper")
)
Export(note, "rw-treasury.html")
