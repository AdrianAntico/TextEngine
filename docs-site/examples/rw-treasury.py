import csv
import textengine as te
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "real-world-gallery" / "data" / "treasury.csv"
with path.open(encoding="utf-8", newline="") as handle:
    last = list(csv.DictReader(handle))[-1]
note = te.Text(
    te.Heading(f"Treasury yields, {last['date']}"),
    te.Metric(label="Two-year", value=last["dgs2"], unit="percent", source=last["date"]),
    te.Metric(label="Ten-year", value=last["dgs10"], unit="percent", source=last["date"]),
    te.Paragraph(f"The spread is {last['spread']} percentage points, the ten-year print minus the two-year print."),
    title=f"Treasury yields, {last['date']}",
    ThemeParams=te.ThemeParams(mode="paper"),
)
dest = "rw-treasury.html"
te.Export(note, dest)
