import csv
import textengine as te
from pathlib import Path

def render(folder):
    folder = Path(folder)
    path = Path(__file__).resolve().parents[1] / "real-world-gallery" / "data" / "earthquakes.csv"
    with path.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    ranked = sorted(rows, key=lambda row: float(row["magnitude"]), reverse=True)[:5]
    items = [f"{row['place']}: magnitude {row['magnitude']}, depth {row['depth_km']} km" for row in ranked]
    note = te.Text(
        te.Heading("Magnitude 6 and over"),
        te.Paragraph(f"The strongest event in this extract is magnitude {ranked[0]['magnitude']}, {ranked[0]['place']}."),
        te.List(items),
        te.Paragraph("The five lines are ordered by the published magnitude. The order was applied in this program."),
        title="Earthquakes",
        ThemeParams=te.ThemeParams(mode="paper"),
    )
    dest = folder / "rw-earthquakes.html"
    te.Export(note, dest)
    return [dest]

if __name__ == "__main__":
    render(Path("."))
