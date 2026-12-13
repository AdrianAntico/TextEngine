import csv
import textengine as te
from pathlib import Path

def render(folder):
    folder = Path(folder)
    path = Path(__file__).resolve().parents[1] / "real-world-gallery" / "data" / "gistemp_annual.csv"
    with path.open(encoding="utf-8", newline="") as handle:
        last = list(csv.DictReader(handle))[-1]
    note = te.Text(
        te.Heading(f"Global anomaly, {last['year']}"),
        te.Metric("Annual anomaly", last["anomaly"], unit="degrees Celsius", source=f"NASA GISTEMP, {last['year']}"),
        te.Paragraph("The value is the published J-D mean. A year with no J-D value is not in the file."),
        title=f"Global anomaly, {last['year']}",
        ThemeParams=te.ThemeParams(mode="paper"),
    )
    dest = folder / "rw-temperature.html"
    te.Export(note, dest)
    return [dest]

if __name__ == "__main__":
    render(Path("."))
