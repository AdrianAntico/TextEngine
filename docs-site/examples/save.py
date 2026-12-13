import textengine as te
from pathlib import Path

def render(folder):
    folder = Path(folder)
    note = te.Text(
        te.Paragraph("The reopened note has the same sentence."),
        title="Saved note",
    )
    te.Save(note, folder / "saved-note.json")
    dest = folder / "save.html"
    te.Export(te.Open(folder / "saved-note.json"), dest)
    return [dest]

if __name__ == "__main__":
    render(Path("."))
