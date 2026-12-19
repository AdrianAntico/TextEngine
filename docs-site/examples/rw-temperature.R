args <- commandArgs(trailingOnly = FALSE)
match <- grep("^--file=", args, value = TRUE)
here <- dirname(normalizePath(sub("^--file=", "", match[[1]])))
read_rows <- function(name) {
  utils::read.csv(file.path(here, "..", "real-world-gallery", "data", name), colClasses = "character")
}

library(TextEngine)
rows <- read_rows("gistemp_annual.csv")
last <- rows[nrow(rows), ]
note <- Text(
  Heading(paste0("Global anomaly, ", last$year)),
  Metric(label = "Annual anomaly", value = last$anomaly, unit = "degrees Celsius", source = paste0("NASA GISTEMP, ", last$year)),
  Paragraph("The value is the published J-D mean for that year."),
  title = paste0("Global anomaly, ", last$year),
  ThemeParams = ThemeParams(mode = "paper")
)
Export(note, "rw-temperature.html")
