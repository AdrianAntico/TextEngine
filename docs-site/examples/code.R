library(TextEngine)

python_source <- paste(
  "def kept_share(cash, supplies):",
  "    return cash / (cash + supplies)",
  sep = "\n"
)
r_source <- paste(
  "kept_share <- function(cash, supplies) {",
  "  cash / (cash + supplies)",
  "}",
  sep = "\n"
)
note <- Text(
  Heading("The same check, in Python and in R"),
  Paragraph("Each block is highlighted for the language you name."),
  Code(text = python_source, language = "python"),
  Code(text = r_source, language = "r"),
  title = "Code",
  ThemeParams = ThemeParams(mode = "paper"),
  TypographyParams = TypographyParams(max_width = 880L)
)
Export(note, "code.html")
Export(note, "code.pptx")
