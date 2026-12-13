import textengine as te

note = te.Text(
    te.Paragraph("The reopened note has the same sentence."),
    title="Saved note",
)
te.Save(note, "saved-note.json")
dest = "save.html"
te.Export(te.Open("saved-note.json"), dest)
