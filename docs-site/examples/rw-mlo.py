import polars as pl
import textengine as te
from pathlib import Path

MONTHS = [None, "January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

path = Path(__file__).resolve().parents[1] / "real-world-gallery" / "data" / "co2_monthly.csv"
rows = pl.read_csv(path, infer_schema=False).tail(12)
month = pl.col("month").cast(pl.Int32).replace_strict(range(1, 13), MONTHS[1:])
items = rows.select(pl.format("{} {}: {} ppm", month, "year", "average")).to_series().to_list()
note = te.Text(
    te.Heading("Mauna Loa monthly mean"),
    te.Paragraph("Each line is a published monthly average."),
    te.List(items),
    title="Mauna Loa",
    ThemeParams=te.ThemeParams(mode="paper"),
)
dest = "rw-mlo.html"
te.Export(note, dest)
