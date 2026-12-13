library(TextEngine)

source <- paste(
  "note <- Text(",
  "  Paragraph(\"Eighteen boats were at the desk.\"),",
  "  title = \"Field note\"",
  ")",
  "Export(note, \"field-note.html\")",
  sep = "\n"
)
note <- Text(
  Code(source, language = "r"),
  title = "Code"
)
Export(note, "code.html")
