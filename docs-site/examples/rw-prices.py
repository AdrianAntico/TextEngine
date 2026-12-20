import polars as pl
import textengine as te
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "real-world-gallery" / "data" / "cpi.csv"
last = pl.read_csv(path, infer_schema=False).row(-1, named=True)
note = te.Text(
    te.Heading(f"Consumer prices, {last['date']}"),
    te.Metric(label="Consumer price index", value=last["index"], unit="1982-84 = 100", source=last["date"]),
    te.Paragraph("The index is the published level for that month."),
    title=f"Consumer prices, {last['date']}",
    ThemeParams=te.ThemeParams(mode="paper"),
)
dest = "rw-prices.html"
te.Export(note, dest)
