import csv
import textengine as te
from pathlib import Path

def load():
    path = Path(__file__).resolve().parents[1] / "real-world-gallery" / "data" / "co2_annual.csv"
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))[-1]

def render(folder):
    folder = Path(folder)
    last = load()
    note = te.Text(
        te.Heading(f"Global mean, {last['year']}"),
        te.Metric("Global annual mean", last["mean"], unit="ppm", uncertainty=last["unc"], source=f"NOAA GML, {last['year']}"),
        te.Paragraph(f"Supplied uncertainty {last['unc']} ppm. Not a confidence interval."),
        title=f"Global mean, {last['year']}",
        ThemeParams=te.ThemeParams(mode="paper"),
    )
    html = folder / "slides.html"
    te.Export(note, html)
    te.Export(note, folder / "slides.pptx")
    return [html]

if __name__ == "__main__":
    render(Path("."))
