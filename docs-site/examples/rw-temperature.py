import csv
import textengine as te
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "real-world-gallery" / "data" / "gistemp_annual.csv"
with path.open(encoding="utf-8", newline="") as handle:
    last = list(csv.DictReader(handle))[-1]
note = te.Text(
    te.Heading(f"Global anomaly, {last['year']}"),
    te.Metric(label="Annual anomaly", value=last["anomaly"], unit="degrees Celsius", source=f"NASA GISTEMP, {last['year']}"),
    te.Paragraph("The value is the published J-D mean for that year."),
    title=f"Global anomaly, {last['year']}",
    ThemeParams=te.ThemeParams(mode="paper"),
)
dest = "rw-temperature.html"
te.Export(note, dest)
