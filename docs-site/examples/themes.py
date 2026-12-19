import textengine as te

def build(mode):
    return te.Text(
        te.Heading("Global annual mean"),
        te.Paragraph("The same figure on paper and on ink."),
        te.Metric(label="Global annual mean", value="425.63", unit="ppm", uncertainty="0.05", source="NOAA GML, 2025"),
        title="2025 global mean",
        ThemeParams=te.ThemeParams(mode=mode),
    )

paper = "theme-paper.html"
ink = "theme-ink.html"
te.Export(build("paper"), paper)
te.Export(build("ink"), ink)
