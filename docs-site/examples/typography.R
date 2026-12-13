library(TextEngine)

note <- Text(
  Paragraph(list(
    Span("The desk counted "),
    Span("eighteen", bold = TRUE),
    Span(" boats, with the word "),
    Span("boats", italic = TRUE),
    Span(" and the token "),
    Span("n = 18", code = TRUE)
  )),
  title = "Typography"
)
Export(note, "typography.html")
