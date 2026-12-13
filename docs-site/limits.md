# Limitations

TextEngine writes one component. It does not assemble a multi-column print layout, and it does not evaluate mathematics or statistics.

- HTML and PowerPoint are the export formats. A `.pptx` path writes one 16:9 slide. A longer deck is a series of `AddToSlide` calls into a deck you already opened. `AddToSlide` does not add slides or change the slide size.
- `Metric` prints the strings you pass. It does not round, convert units, or turn an uncertainty string into an interval.
- `Equation` typesets LaTeX. It does not compute a value.
- `Quote` takes blocks such as `Paragraph`. A bare string is read one character at a time and is rejected.
- The slides extra is optional. Install `textengine-py[slides]` before writing a `.pptx` file. Import the package as `textengine`.
- Paper is the light surface and the default. Ink is the dark surface. An accent is a six-digit hex color you supply.
- Fonts for mathematics travel with the HTML file. A component with no equation can omit those fonts through `AssetParams`.
- Linked images stay dependent on the network. A raster data URI travels with the file.
