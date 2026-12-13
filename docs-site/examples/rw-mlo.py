import csv
import textengine as te
from pathlib import Path

MONTHS = [None, "January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

def render(folder):
    folder = Path(folder)
    path = Path(__file__).resolve().parents[1] / "real-world-gallery" / "data" / "co2_monthly.csv"
    with path.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))[-12:]
    items = [f"{MONTHS[int(row['month'])]} {row['year']}: {row['average']} ppm" for row in rows]
    note = te.Text(
        te.Heading("Mauna Loa monthly mean"),
        te.Paragraph("Each line is a published monthly average. The deseasonalized value stays in the file and is not drawn here."),
        te.List(items),
        title="Mauna Loa",
        ThemeParams=te.ThemeParams(mode="paper"),
    )
    dest = folder / "rw-mlo.html"
    te.Export(note, dest)
    return [dest]

if __name__ == "__main__":
    render(Path("."))
