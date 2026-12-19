import csv
import textengine as te
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "real-world-gallery" / "data" / "cpi.csv"
with path.open(encoding="utf-8", newline="") as handle:
    last = list(csv.DictReader(handle))[-1]
note = te.Text(
    te.Heading(f"Consumer prices, {last['date']}"),
    te.Metric(label="Consumer price index", value=last["index"], unit="1982-84 = 100", source=last["date"]),
    te.Paragraph("The index is the published level for that month."),
    title=f"Consumer prices, {last['date']}",
    ThemeParams=te.ThemeParams(mode="paper"),
)
dest = "rw-prices.html"
te.Export(note, dest)
