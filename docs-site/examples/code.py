import textengine as te
from pathlib import Path

def render(folder):
    folder = Path(folder)
    source = "\n".join([
        "note <- Text(",
        "  Paragraph(\"Eighteen boats were at the desk.\"),",
        "  title = \"Field note\"",
        ")",
        "Export(note, \"field-note.html\")",
    ])
    note = te.Text(
        te.Code(source, language="r"),
        title="Code",
    )
    dest = folder / "code.html"
    te.Export(note, dest)
    return [dest]

if __name__ == "__main__":
    render(Path("."))
