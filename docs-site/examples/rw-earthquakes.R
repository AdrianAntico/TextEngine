args <- commandArgs(trailingOnly = FALSE)
match <- grep("^--file=", args, value = TRUE)
here <- dirname(normalizePath(sub("^--file=", "", match[[1]])))
read_rows <- function(name) {
  data.table::fread(file.path(here, "..", "real-world-gallery", "data", name), colClasses = "character")
}

library(TextEngine)
rows <- read_rows("earthquakes.csv")
top <- head(rows[order(-as.numeric(magnitude))], 5)
items <- paste0(top$place, ": magnitude ", top$magnitude, ", depth ", top$depth_km, " km")
note <- Text(
  Heading("Magnitude 6 and over"),
  Paragraph(paste0("The strongest event in this extract is magnitude ", top$magnitude[[1]], ", ", top$place[[1]], ".")),
  List(as.list(items)),
  Paragraph("The five lines are ordered by the published magnitude. The order was applied in this program."),
  title = "Earthquakes",
  ThemeParams = ThemeParams(mode = "paper")
)
Export(note, "rw-earthquakes.html")
