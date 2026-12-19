# Documents

Write a page: a heading, the paragraph, a figure, and the source, in the order you pass them.

<iframe class="live" src="../live/documents.html" title="Documents"></iframe>

![Documents](../images/documents.png){.shot}

=== "R"

    ```r
    library(TextEngine)

    note <- Text(
      Heading("Global annual mean"),
      Paragraph("NOAA GML records 425.63 ppm for 2025."),
      Metric(label = "Global annual mean", value = "425.63", unit = "ppm", uncertainty = "0.05", source = "NOAA GML, 2025"),
      Reference(label = "NOAA GML", content = "Annual mean CO2", href = "https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_annmean_gl.txt"),
      title = "2025 global mean"
    )
    Export(note, "documents.html")
    ```

    [Download the R program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/documents.R)

=== "Python"

    ```python
    import textengine as te

    note = te.Text(
        te.Heading("Global annual mean"),
        te.Paragraph("NOAA GML records 425.63 ppm for 2025."),
        te.Metric(label="Global annual mean", value="425.63", unit="ppm", uncertainty="0.05", source="NOAA GML, 2025"),
        te.Reference(label="NOAA GML", content="Annual mean CO2", href="https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_annmean_gl.txt"),
        title="2025 global mean",
    )
    dest = "documents.html"
    te.Export(note, dest)
    ```

    [Download the Python program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/documents.py)


## Options that matter

- Heading, Paragraph, Metric, and Reference are blocks in one component.
- Reference takes a label, the text you supply, and an http or https URL.
- The title is the component title.
