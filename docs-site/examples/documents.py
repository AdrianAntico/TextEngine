import textengine as te

note = te.Text(
    te.Heading("Global annual mean"),
    te.Paragraph("NOAA GML records 425.63 ppm for 2025."),
    te.Metric("Global annual mean", "425.63", unit="ppm", uncertainty="0.05", source="NOAA GML, 2025"),
    te.Reference("NOAA GML", "Annual mean CO2", "https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_annmean_gl.txt"),
    title="2025 global mean",
)
dest = "documents.html"
te.Export(note, dest)
