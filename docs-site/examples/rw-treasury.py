import csv
import textengine as te
from pathlib import Path

def render(folder):
    folder = Path(folder)
    path = Path(__file__).resolve().parents[1] / "real-world-gallery" / "data" / "treasury.csv"
    with path.open(encoding="utf-8", newline="") as handle:
        last = list(csv.DictReader(handle))[-1]
    note = te.Text(
        te.Heading(f"Treasury yields, {last['date']}"),
        te.Metric("Two-year", last["dgs2"], unit="percent", source=last["date"]),
        te.Metric("Ten-year", last["dgs10"], unit="percent", source=last["date"]),
        te.Paragraph(f"The spread in the snapshot is {last['spread']} percentage points. It is the ten-year print minus the two-year print, calculated while the snapshot was built."),
        title=f"Treasury yields, {last['date']}",
        ThemeParams=te.ThemeParams(mode="paper"),
    )
    dest = folder / "rw-treasury.html"
    te.Export(note, dest)
    return [dest]

if __name__ == "__main__":
    render(Path("."))
