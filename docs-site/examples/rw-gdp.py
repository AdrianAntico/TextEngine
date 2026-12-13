import csv
import textengine as te
from pathlib import Path

def render(folder):
    folder = Path(folder)
    path = Path(__file__).resolve().parents[1] / "real-world-gallery" / "data" / "gdp.csv"
    with path.open(encoding="utf-8", newline="") as handle:
        usa = next(row for row in csv.DictReader(handle) if row["country"] == "United States")
    note = te.Text(
        te.Heading("United States GDP, 2024"),
        te.Metric("GDP", usa["gdp"], unit="current US dollars", source="World Bank, 2024"),
        te.Paragraph("The file keeps the twelve largest published values, ordered while the snapshot was built."),
        title="United States GDP, 2024",
        ThemeParams=te.ThemeParams(mode="paper"),
    )
    dest = folder / "rw-gdp.html"
    te.Export(note, dest)
    return [dest]

if __name__ == "__main__":
    render(Path("."))
