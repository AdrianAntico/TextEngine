import polars as pl
import textengine as te
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "real-world-gallery" / "data" / "unemployment.csv"
last = pl.read_csv(path, infer_schema=False).row(-1, named=True)
note = te.Text(
    te.Heading(f"Unemployment, {last['date']}"),
    te.Metric(label="Unemployment rate", value=last["rate"], unit="percent", source=last["date"]),
    te.Paragraph("The rate is the published percent. It was not divided or multiplied here."),
    title=f"Unemployment, {last['date']}",
    ThemeParams=te.ThemeParams(mode="paper"),
)
dest = "rw-unemployment.html"
te.Export(note, dest)
