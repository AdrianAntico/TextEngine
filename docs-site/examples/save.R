library(TextEngine)

note <- Text(
  Paragraph("The reopened note has the same sentence."),
  title = "Saved note"
)
Save(note, "saved-note.json")
Export(Open("saved-note.json"), "save.html")
