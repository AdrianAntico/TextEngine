library(TextEngine)

note <- Text(
  Heading("Field note"),
  Paragraph("Eighteen boats were at the desk."),
  title = "Field note"
)
Export(note, "field-note.html")
