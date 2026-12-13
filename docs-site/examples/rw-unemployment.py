import csv
import textengine as te
from pathlib import Path

def render(folder):
    folder = Path(folder)
    path = Path(__file__).resolve().parents[1] / "real-world-gallery" / "data" / "unemployment.csv"
    with path.open(encoding="utf-8", newline="") as handle:
        last = list(csv.DictReader(handle))[-1]
    note = te.Text(
        te.Heading(f"Unemployment, {last['date']}"),
        te.Metric("Unemployment rate", last["rate"], unit="percent", source=last["date"]),
        te.Paragraph("The rate is the published percent. It was not divided or multiplied here."),
        title=f"Unemployment, {last['date']}",
        ThemeParams=te.ThemeParams(mode="paper"),
    )
    dest = folder / "rw-unemployment.html"
    te.Export(note, dest)
    return [dest]

if __name__ == "__main__":
    render(Path("."))
