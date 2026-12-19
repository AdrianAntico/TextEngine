library(TextEngine)

build <- function(mode) {
  Text(
    Heading("Global annual mean"),
    Paragraph("The same figure on paper and on ink."),
    Metric(label = "Global annual mean", value = "425.63", unit = "ppm", uncertainty = "0.05", source = "NOAA GML, 2025"),
    title = "2025 global mean",
    ThemeParams = ThemeParams(mode = mode)
  )
}
Export(build("paper"), "theme-paper.html")
Export(build("ink"), "theme-ink.html")
