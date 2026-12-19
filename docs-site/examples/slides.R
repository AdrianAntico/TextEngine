library(TextEngine)

args <- commandArgs(trailingOnly = FALSE)
match <- grep("^--file=", args, value = TRUE)
here <- dirname(normalizePath(sub("^--file=", "", match[[1]])))
path <- file.path(here, "..", "real-world-gallery", "data", "co2_annual.csv")
rows <- utils::read.csv(path, colClasses = "character")
last <- rows[nrow(rows), ]
note <- Text(
  Heading(paste0("Global mean, ", last$year)),
  Metric(label = "Global annual mean", value = last$mean, unit = "ppm", uncertainty = last$unc, source = paste0("NOAA GML, ", last$year)),
  Paragraph(paste0("Supplied uncertainty ", last$unc, " ppm. Not a confidence interval.")),
  title = paste0("Global mean, ", last$year),
  ThemeParams = ThemeParams(mode = "paper")
)
Export(note, "slides.html")
Export(note, "slides.pptx")
