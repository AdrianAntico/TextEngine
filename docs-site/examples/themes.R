library(TextEngine)

build <- function(mode) {
  Text(
    Heading("Field note"),
    Paragraph("The same words on paper and on ink."),
    Metric("Boats at the desk", "18", unit = "boats", source = "Tuesday count"),
    title = "Field note",
    ThemeParams = ThemeParams(mode = mode)
  )
}
Export(build("paper"), "theme-paper.html")
Export(build("ink"), "theme-ink.html")
