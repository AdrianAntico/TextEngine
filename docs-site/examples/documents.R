library(TextEngine)

note <- Text(
  Heading("Desk count"),
  Paragraph("Eighteen boats were at the desk. The sentence is the count that was supplied."),
  Reference("Note", "The count is the sentence above. It is not taken from a public file.", "https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/documents.R"),
  title = "Desk count"
)
Export(note, "documents.html")
