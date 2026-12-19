import textengine as te

note = te.Text(
    te.Heading("Three published figures"),
    te.Paragraph(
        "NOAA GML records 425.63 ppm for 2025. "
        "NASA GISTEMP records 1.19 degrees Celsius for 2025. "
        "The Bureau of Labor Statistics records 4.0 percent unemployment on 2026-11-01."
    ),
    te.Metric(label="Global annual mean CO2", value="425.63", unit="ppm", uncertainty="0.05", source="NOAA GML, 2025"),
    te.Paragraph("Supplied uncertainty 0.05 ppm. Not a confidence interval."),
    te.Metric(label="Global temperature anomaly", value="1.19", unit="degrees Celsius", source="NASA GISTEMP, 2025"),
    te.Metric(label="Unemployment rate", value="4.0", unit="percent", source="BLS, 2026-11-01"),
    title="Briefing",
    ThemeParams=te.ThemeParams(mode="paper"),
    TypographyParams=te.TypographyParams(max_width=960),
)
te.Export(note, "rw-briefing.html")
