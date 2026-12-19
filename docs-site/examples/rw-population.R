args <- commandArgs(trailingOnly = FALSE)
match <- grep("^--file=", args, value = TRUE)
here <- dirname(normalizePath(sub("^--file=", "", match[[1]])))
read_rows <- function(name) {
  utils::read.csv(file.path(here, "..", "real-world-gallery", "data", name), colClasses = "character")
}

library(TextEngine)
rows <- read_rows("population.csv")
usa <- rows[rows$name == "United States", ]
note <- Text(
  Heading("United States, 2024"),
  Metric(label = "Population", value = usa$population, unit = "people", source = "World Bank, 2024"),
  Paragraph("This is the published country value. Region rows in the file have an empty population cell, and no region total is added here."),
  title = "United States, 2024",
  ThemeParams = ThemeParams(mode = "paper")
)
Export(note, "rw-population.html")
