import textengine as te
from pathlib import Path

def build(mode):
    return te.Text(
        te.Heading("Field note"),
        te.Paragraph("The same words on paper and on ink."),
        te.Metric("Boats at the desk", "18", unit="boats", source="Tuesday count"),
        title="Field note",
        ThemeParams=te.ThemeParams(mode=mode),
    )

def render(folder):
    folder = Path(folder)
    paper = folder / "theme-paper.html"
    ink = folder / "theme-ink.html"
    te.Export(build("paper"), paper)
    te.Export(build("ink"), ink)
    return [paper, ink]

if __name__ == "__main__":
    render(Path("."))
