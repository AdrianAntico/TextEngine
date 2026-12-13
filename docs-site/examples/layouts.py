import textengine as te
from pathlib import Path

def render(folder):
    folder = Path(folder)
    note = te.Text(
        te.Heading("What was counted"),
        te.List(["Boats at the desk", "The hour of the count", "The person who counted"]),
        te.Quote([te.Paragraph("Eighteen boats were at the desk.")]),
        te.Disclosure("How to read this", [te.Paragraph("The list is the supplied items. Nothing was totaled.")]),
        title="Layout",
    )
    dest = folder / "layouts.html"
    te.Export(note, dest)
    return [dest]

if __name__ == "__main__":
    render(Path("."))
