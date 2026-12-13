import csv
import textengine as te
from pathlib import Path

def render(folder):
    folder = Path(folder)
    path = Path(__file__).resolve().parents[1] / "real-world-gallery" / "data" / "co2_annual.csv"
    with path.open(encoding="utf-8", newline="") as handle:
        last = list(csv.DictReader(handle))[-1]
    note = te.Text(
        te.Heading(f"Global mean CO2, {last['year']}"),
        te.Metric("Global annual mean", last["mean"], unit="ppm", uncertainty=last["unc"], source=f"NOAA GML, {last['year']}"),
        te.Paragraph(f"Supplied uncertainty {last['unc']} ppm. Not a confidence interval."),
        te.Reference("NOAA", "Globally averaged marine surface annual mean.", "https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_annmean_gl.txt"),
        title=f"Global mean CO2, {last['year']}",
        ThemeParams=te.ThemeParams(mode="paper"),
    )
    dest = folder / "rw-co2.html"
    te.Export(note, dest)
    return [dest]

if __name__ == "__main__":
    render(Path("."))
