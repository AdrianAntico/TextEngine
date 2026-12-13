import csv
import textengine as te
from pathlib import Path

def last_row(name):
    path = Path(__file__).resolve().parents[1] / "real-world-gallery" / "data" / name
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))[-1]

def render(folder):
    folder = Path(folder)
    carbon = last_row("co2_annual.csv")
    temperature = last_row("gistemp_annual.csv")
    unemployment = last_row("unemployment.csv")
    note = te.Text(
        te.Heading("Three published figures"),
        te.Metric("Global annual mean CO2", carbon["mean"], unit="ppm", uncertainty=carbon["unc"], source=f"NOAA GML, {carbon['year']}"),
        te.Paragraph(f"Supplied uncertainty {carbon['unc']} ppm. Not a confidence interval."),
        te.Metric("Global temperature anomaly", temperature["anomaly"], unit="degrees Celsius", source=f"NASA GISTEMP, {temperature['year']}"),
        te.Metric("Unemployment rate", unemployment["rate"], unit="percent", source=unemployment["date"]),
        title="Briefing",
        ThemeParams=te.ThemeParams(mode="paper"),
    )
    dest = folder / "rw-briefing.html"
    te.Export(note, dest)
    return [dest]

if __name__ == "__main__":
    render(Path("."))
