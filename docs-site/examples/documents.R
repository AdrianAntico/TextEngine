library(TextEngine)

note <- Text(
  Heading("Global annual mean"),
  Paragraph("NOAA GML records 425.63 ppm for 2025."),
  Metric("Global annual mean", "425.63", unit = "ppm", uncertainty = "0.05", source = "NOAA GML, 2025"),
  Reference("NOAA GML", "Annual mean CO2", "https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_annmean_gl.txt"),
  title = "2025 global mean"
)
Export(note, "documents.html")
