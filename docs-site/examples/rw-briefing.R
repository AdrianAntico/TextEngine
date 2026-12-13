args <- commandArgs(trailingOnly = FALSE)
match <- grep("^--file=", args, value = TRUE)
here <- dirname(normalizePath(sub("^--file=", "", match[[1]])))
read_rows <- function(name) {
  utils::read.csv(file.path(here, "..", "real-world-gallery", "data", name), colClasses = "character")
}

library(TextEngine)
carbon <- read_rows("co2_annual.csv")
carbon <- carbon[nrow(carbon), ]
temperature <- read_rows("gistemp_annual.csv")
temperature <- temperature[nrow(temperature), ]
unemployment <- read_rows("unemployment.csv")
unemployment <- unemployment[nrow(unemployment), ]
note <- Text(
  Heading("Three published figures"),
  Metric("Global annual mean CO2", carbon$mean, unit = "ppm", uncertainty = carbon$unc, source = paste0("NOAA GML, ", carbon$year)),
  Paragraph(paste0("Supplied uncertainty ", carbon$unc, " ppm. Not a confidence interval.")),
  Metric("Global temperature anomaly", temperature$anomaly, unit = "degrees Celsius", source = paste0("NASA GISTEMP, ", temperature$year)),
  Metric("Unemployment rate", unemployment$rate, unit = "percent", source = unemployment$date),
  title = "Briefing",
  ThemeParams = ThemeParams(mode = "paper")
)
Export(note, "rw-briefing.html")
