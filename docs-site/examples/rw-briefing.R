library(TextEngine)
note <- Text(
  Heading("Three published figures"),
  Paragraph(paste0(
    "NOAA GML records 425.63 ppm for 2025. ",
    "NASA GISTEMP records 1.19 degrees Celsius for 2025. ",
    "The Bureau of Labor Statistics records 4.0 percent unemployment on 2026-11-01."
  )),
  Metric(label = "Global annual mean CO2", value = "425.63", unit = "ppm", uncertainty = "0.05", source = "NOAA GML, 2025"),
  Paragraph("Supplied uncertainty 0.05 ppm. Not a confidence interval."),
  Metric(label = "Global temperature anomaly", value = "1.19", unit = "degrees Celsius", source = "NASA GISTEMP, 2025"),
  Metric(label = "Unemployment rate", value = "4.0", unit = "percent", source = "BLS, 2026-11-01"),
  title = "Briefing",
  ThemeParams = ThemeParams(mode = "paper"),
  TypographyParams = TypographyParams(max_width = 960L)
)
Export(note, "rw-briefing.html")
