import csv
import textengine as te
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "real-world-gallery" / "data" / "gdp.csv"
with path.open(encoding="utf-8", newline="") as handle:
    usa = next(row for row in csv.DictReader(handle) if row["country"] == "United States")
note = te.Text(
    te.Heading("United States GDP, 2024"),
    te.Metric(label="GDP", value=usa["gdp"], unit="current US dollars", source="World Bank, 2024"),
    te.Paragraph(f"The United States published {usa['gdp']} current US dollars for 2024."),
    title="United States GDP, 2024",
    ThemeParams=te.ThemeParams(mode="paper"),
)
dest = "rw-gdp.html"
te.Export(note, dest)
