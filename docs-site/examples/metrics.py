import csv
import textengine as te
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "real-world-gallery" / "data" / "co2_annual.csv"
with path.open(encoding="utf-8", newline="") as handle:
    last = list(csv.DictReader(handle))[-1]
note = te.Text(
    te.Metric(label="Global annual mean", value=last["mean"], unit="ppm", uncertainty=last["unc"], source=f"NOAA GML, {last['year']}"),
    te.Paragraph(f"Supplied uncertainty {last['unc']} ppm. Not a confidence interval."),
    title=f"Global annual mean, {last['year']}",
    ThemeParams=te.ThemeParams(mode="paper"),
)
dest = "metrics.html"
te.Export(note, dest)
