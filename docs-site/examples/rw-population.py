import csv
import textengine as te
from pathlib import Path

def render(folder):
    folder = Path(folder)
    path = Path(__file__).resolve().parents[1] / "real-world-gallery" / "data" / "population.csv"
    with path.open(encoding="utf-8", newline="") as handle:
        usa = next(row for row in csv.DictReader(handle) if row["name"] == "United States")
    note = te.Text(
        te.Heading("United States, 2024"),
        te.Metric("Population", usa["population"], unit="people", source="World Bank, 2024"),
        te.Paragraph("This is the published country value. Region rows in the file have an empty population cell, and no region total is added here."),
        title="United States, 2024",
        ThemeParams=te.ThemeParams(mode="paper"),
    )
    dest = folder / "rw-population.html"
    te.Export(note, dest)
    return [dest]

if __name__ == "__main__":
    render(Path("."))
