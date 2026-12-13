import textengine as te
from pathlib import Path

def render(folder):
    folder = Path(folder)
    note = te.Text(
        te.Paragraph([
            te.Span("The desk counted "),
            te.Span("eighteen", bold=True),
            te.Span(" boats, with the word "),
            te.Span("boats", italic=True),
            te.Span(" and the token "),
            te.Span("n = 18", code=True),
        ]),
        title="Typography",
    )
    dest = folder / "typography.html"
    te.Export(note, dest)
    return [dest]

if __name__ == "__main__":
    render(Path("."))
