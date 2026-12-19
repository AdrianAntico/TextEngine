args <- commandArgs(trailingOnly = FALSE)
match <- grep("^--file=", args, value = TRUE)
here <- dirname(normalizePath(sub("^--file=", "", match[[1]])))
read_rows <- function(name) {
  utils::read.csv(file.path(here, "..", "real-world-gallery", "data", name), colClasses = "character")
}

library(TextEngine)
rows <- read_rows("unemployment.csv")
last <- rows[nrow(rows), ]
note <- Text(
  Heading(paste0("Unemployment, ", last$date)),
  Metric(label = "Unemployment rate", value = last$rate, unit = "percent", source = last$date),
  Paragraph("The rate is the published percent. It was not divided or multiplied here."),
  title = paste0("Unemployment, ", last$date),
  ThemeParams = ThemeParams(mode = "paper")
)
Export(note, "rw-unemployment.html")
