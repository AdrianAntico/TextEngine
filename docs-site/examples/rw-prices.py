import csv
import textengine as te
from pathlib import Path

def render(folder):
    folder = Path(folder)
    path = Path(__file__).resolve().parents[1] / "real-world-gallery" / "data" / "cpi.csv"
    with path.open(encoding="utf-8", newline="") as handle:
        last = list(csv.DictReader(handle))[-1]
    note = te.Text(
        te.Heading(f"Consumer prices, {last['date']}"),
        te.Metric("Consumer price index", last["index"], unit="1982-84 = 100", source=last["date"]),
        te.Paragraph("The index is the published level. It is not a rate of change."),
        title=f"Consumer prices, {last['date']}",
        ThemeParams=te.ThemeParams(mode="paper"),
    )
    dest = folder / "rw-prices.html"
    te.Export(note, dest)
    return [dest]

if __name__ == "__main__":
    render(Path("."))
