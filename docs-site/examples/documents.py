import textengine as te
from pathlib import Path

def render(folder):
    folder = Path(folder)
    note = te.Text(
        te.Heading("Desk count"),
        te.Paragraph("Eighteen boats were at the desk. The sentence is the count that was supplied."),
        te.Reference("Note", "The count is the sentence above. It is not taken from a public file.", "https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/documents.py"),
        title="Desk count",
    )
    dest = folder / "documents.html"
    te.Export(note, dest)
    return [dest]

if __name__ == "__main__":
    render(Path("."))
