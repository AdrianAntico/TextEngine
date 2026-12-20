args <- commandArgs(trailingOnly = FALSE)
match <- grep("^--file=", args, value = TRUE)
here <- dirname(normalizePath(sub("^--file=", "", match[[1]])))
read_rows <- function(name) {
  data.table::fread(file.path(here, "..", "real-world-gallery", "data", name), colClasses = "character")
}

library(TextEngine)
months <- c("January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December")
rows <- read_rows("co2_monthly.csv")
rows <- utils::tail(rows, 12)
items <- paste0(months[as.integer(rows$month)], " ", rows$year, ": ", rows$average, " ppm")
note <- Text(
  Heading("Mauna Loa monthly mean"),
  Paragraph("Each line is a published monthly average."),
  List(as.list(items)),
  title = "Mauna Loa",
  ThemeParams = ThemeParams(mode = "paper")
)
Export(note, "rw-mlo.html")
