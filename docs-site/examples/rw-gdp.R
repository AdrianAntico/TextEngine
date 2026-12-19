args <- commandArgs(trailingOnly = FALSE)
match <- grep("^--file=", args, value = TRUE)
here <- dirname(normalizePath(sub("^--file=", "", match[[1]])))
read_rows <- function(name) {
  utils::read.csv(file.path(here, "..", "real-world-gallery", "data", name), colClasses = "character")
}

library(TextEngine)
rows <- read_rows("gdp.csv")
usa <- rows[rows$country == "United States", ]
note <- Text(
  Heading("United States GDP, 2024"),
  Metric(label = "GDP", value = usa$gdp, unit = "current US dollars", source = "World Bank, 2024"),
  Paragraph(paste0("The United States published ", usa$gdp, " current US dollars for 2024.")),
  title = "United States GDP, 2024",
  ThemeParams = ThemeParams(mode = "paper")
)
Export(note, "rw-gdp.html")
