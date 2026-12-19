args <- commandArgs(trailingOnly = FALSE)
match <- grep("^--file=", args, value = TRUE)
here <- dirname(normalizePath(sub("^--file=", "", match[[1]])))
read_rows <- function(name) {
  utils::read.csv(file.path(here, "..", "real-world-gallery", "data", name), colClasses = "character")
}

library(TextEngine)
rows <- read_rows("co2_annual.csv")
last <- rows[nrow(rows), ]
note <- Text(
  Heading(paste0("Global mean CO2, ", last$year)),
  Metric(label = "Global annual mean", value = last$mean, unit = "ppm", uncertainty = last$unc, source = paste0("NOAA GML, ", last$year)),
  Paragraph(paste0("Supplied uncertainty ", last$unc, " ppm. Not a confidence interval.")),
  Reference(label = "NOAA", content = "Globally averaged marine surface annual mean.", href = "https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_annmean_gl.txt"),
  title = paste0("Global mean CO2, ", last$year),
  ThemeParams = ThemeParams(mode = "paper")
)
Export(note, "rw-co2.html")
