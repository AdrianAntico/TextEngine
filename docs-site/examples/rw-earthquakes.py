import polars as pl
import textengine as te
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "real-world-gallery" / "data" / "earthquakes.csv"
ranked = (
    pl.read_csv(path, infer_schema=False)
    .sort(pl.col("magnitude").cast(pl.Float64), descending=True, maintain_order=True)
    .head(5)
)
items = ranked.select(
    pl.format("{}: magnitude {}, depth {} km", "place", "magnitude", "depth_km")
).to_series().to_list()
note = te.Text(
    te.Heading("Magnitude 6 and over"),
    te.Paragraph(f"The strongest event in this extract is magnitude {ranked[0]['magnitude']}, {ranked[0]['place']}."),
    te.List(items),
    te.Paragraph("The five lines are ordered by the published magnitude. The order was applied in this program."),
    title="Earthquakes",
    ThemeParams=te.ThemeParams(mode="paper"),
)
dest = "rw-earthquakes.html"
te.Export(note, dest)
