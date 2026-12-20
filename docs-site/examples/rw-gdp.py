import polars as pl
import textengine as te
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "real-world-gallery" / "data" / "gdp.csv"
usa = pl.read_csv(path, infer_schema=False).filter(pl.col("country") == "United States").row(0, named=True)
note = te.Text(
    te.Heading("United States GDP, 2024"),
    te.Metric(label="GDP", value=usa["gdp"], unit="current US dollars", source="World Bank, 2024"),
    te.Paragraph(f"The United States published {usa['gdp']} current US dollars for 2024."),
    title="United States GDP, 2024",
    ThemeParams=te.ThemeParams(mode="paper"),
)
dest = "rw-gdp.html"
te.Export(note, dest)
