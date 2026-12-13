# TextEngine

Write the same field note in R and Python. The characters you type are the characters on the page. R and Python are both version 2.2.0.

[![Field note for 2024: 422.79 ppm, the dry-air ratio, displayed code, and a signed zero](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/hero.png)](https://github.com/AdrianAntico/TextEngine/blob/main/dev/examples/readme_gallery.py)

Install as `textengine-py`, import as `textengine`.

```sh
pip install textengine-py
```

PowerPoint support is `pip install "textengine-py[slides]"`.

[![419.35 ppm on paper and on ink](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/themes.png)](https://github.com/AdrianAntico/TextEngine/blob/main/dev/examples/readme_gallery.py)

Paper on the left, ink on the right. Both say 419.35 ppm.

## Why TextEngine?

- **Open the same note from R or Python.** The [30-second note](https://github.com/AdrianAntico/TextEngine#a-note-in-30-seconds) is one `Text` call on both sides.
- **Read `-0` back as `-0`.** The [witness](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/witness.png) also keeps `1.0000000000000002`.
- **Leave the unit on the number.** [422.79 ppm and 419.35 ppm](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/annual.png) sit next to the NOAA file.
- **See the expression you wrote.** [The dry-air ratio](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/ratio.png) is drawn on the page.
- **Hand someone one HTML file.** [`Export`](https://github.com/AdrianAntico/TextEngine/blob/main/docs/guides/INTEGRATION.md) writes that file. A slide needs `textengine-py[slides]`.
- **Look up the next call.** [`Discover("Export")`](https://github.com/AdrianAntico/TextEngine/blob/main/docs/api/API.md) lists its arguments.

[Compare TextEngine with python-pptx and officer](https://github.com/AdrianAntico/TextEngine#how-it-compares)

## A note in 30 seconds

Can a page show a signed zero, a 17-digit witness, and 422.79 ppm without turning any of them into a float?

```python
from textengine import (
    Export, Heading, Metric, Paragraph, Span, StyleParams, Text,
    TypographyParams,
)

note = Text(
    Heading("The characters you supply are the value.", level=1),
    Metric("Signed zero", "-0"),
    Paragraph([
        Span("The next witness is "),
        Span("1.0000000000000002", code=True),
        Span(". Neither value is passed through a binary float."),
    ]),
    Metric(
        "2024 mean", "422.79", "ppm",
        uncertainty="Supplied uncertainty 0.09 ppm. Not a confidence interval.",
    ),
    title="Field note",
    TypographyParams=TypographyParams(
        font_size=22, line_height=1.45, max_width=760
    ),
    StyleParams=StyleParams(
        padding=28, border_width=1,
        border_color="#dce5e9", radius=16
    ),
)

Export(note, "field-note.html")
```

Open `field-note.html`. Read **-0**, then `1.0000000000000002`, then **422.79 ppm**.

[![Signed zero, the witness 1.0000000000000002, and 422.79 ppm](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/example.png)](https://github.com/AdrianAntico/TextEngine/blob/main/dev/examples/readme_gallery.py)

## Gallery

Each picture is a rendered note from [dev/examples/readme_gallery.py](https://github.com/AdrianAntico/TextEngine/blob/main/dev/examples/readme_gallery.py).

| | | |
|---|---|---|
| [![422.79 and 419.35](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/annual.png)](https://github.com/AdrianAntico/TextEngine/blob/main/dev/examples/readme_gallery.py) | [![The ratio](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/ratio.png)](https://github.com/AdrianAntico/TextEngine/blob/main/dev/examples/readme_gallery.py) | [![Signed zero](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/witness.png)](https://github.com/AdrianAntico/TextEngine/blob/main/dev/examples/readme_gallery.py) |
| [![Displayed code](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/protocol.png)](https://github.com/AdrianAntico/TextEngine/blob/main/dev/examples/readme_gallery.py) | [![Three checks](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/findings.png)](https://github.com/AdrianAntico/TextEngine/blob/main/dev/examples/readme_gallery.py) | [![The quotation](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/scope.png)](https://github.com/AdrianAntico/TextEngine/blob/main/dev/examples/readme_gallery.py) |
| [![Ink](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/ink.png)](https://github.com/AdrianAntico/TextEngine/blob/main/dev/examples/readme_gallery.py) | [![The file](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/provenance.png)](https://github.com/AdrianAntico/TextEngine/blob/main/dev/examples/readme_gallery.py) | [![The handover](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/handover.png)](https://github.com/AdrianAntico/TextEngine/blob/main/dev/examples/readme_gallery.py) |

## Limits

TextEngine does not estimate, round, or invent a confidence interval. Code on the page is displayed and is not executed. Export writes HTML, or PPTX when `textengine-py[slides]` is installed. It does not write a Word document.

## License

[TextEngine on GitHub](https://github.com/AdrianAntico/TextEngine) is available under the [Apache License, Version 2.0](https://github.com/AdrianAntico/TextEngine/blob/main/LICENSE).
