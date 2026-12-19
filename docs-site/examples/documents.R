library(TextEngine)

note <- Text(
  Heading("Global annual mean"),
  Paragraph("NOAA GML records 425.63 ppm for 2025."),
  Metric(label = "Global annual mean", value = "425.63", unit = "ppm", uncertainty = "0.05", source = "NOAA GML, 2025"),
  Reference(label = "NOAA GML", content = "Annual mean CO2", href = "https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_annmean_gl.txt"),
  title = "2025 global mean"
)
Export(note, "documents.html")
