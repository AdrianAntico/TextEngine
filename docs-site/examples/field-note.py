import textengine as te
from pathlib import Path

def render(folder):
    folder = Path(folder)
    note = te.Text(
        te.Heading("Field note"),
        te.Paragraph("Eighteen boats were at the desk."),
        title="Field note",
    )
    dest = folder / "field-note.html"
    te.Export(note, dest)
    return [dest]

if __name__ == "__main__":
    render(Path("."))
