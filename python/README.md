# TextEngine

Write the same field note in R and Python, keep every digit you supplied, and open it in a browser. R and Python are both version 2.2.0.

[![A TextEngine field note: 422.79 ppm, the dry-air ratio, displayed code, and a signed zero](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/hero.png)](https://github.com/AdrianAntico/TextEngine/blob/main/dev/examples/readme_gallery.py)

Install as `textengine-py`, import as `textengine`.

```sh
pip install textengine-py
```

PowerPoint support is `pip install "textengine-py[slides]"`.

## Why TextEngine?

- **Learn one set of constructors.** The [30-second note](https://github.com/AdrianAntico/TextEngine#a-note-in-30-seconds) is the same `Text` call in R and in Python.
- **Keep the characters you typed.** [`-0` and `1.0000000000000002`](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/witness.png) stay on the page as decimal text.
- **Leave the unit, the uncertainty, and the source on the number.** The [2024 and 2023 means](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/annual.png) show the supplied ppm values and the NOAA file.
- **Typeset an expression.** [KaTeX draws the ratio you wrote](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/ratio.png). The page says the engine does not evaluate it.
- **Hand someone one HTML file.** A slide is the optional extra `textengine-py[slides]`. For a deck of shapes, python-pptx is the easier tool. For a Word file, officer is the easier tool.

[Compare TextEngine with python-pptx and officer](https://github.com/AdrianAntico/TextEngine#how-it-compares)

## A note in 30 seconds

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

Open `field-note.html`. Read `-0`, then `1.0000000000000002`, then 422.79 ppm. The uncertainty line is the sentence you supplied.

[![Signed zero, the witness 1.0000000000000002, and 422.79 ppm with its supplied uncertainty](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/example.png)](https://github.com/AdrianAntico/TextEngine/blob/main/dev/examples/readme_gallery.py)

## Gallery

Each picture is a rendered note from [dev/examples/readme_gallery.py](https://github.com/AdrianAntico/TextEngine/blob/main/dev/examples/readme_gallery.py). Paper is light. Ink is dark. Each picture includes its own surface.

| | | |
|---|---|---|
| [![Two years](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/annual.png)](https://github.com/AdrianAntico/TextEngine/blob/main/dev/examples/readme_gallery.py) | [![Dry-air ratio](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/ratio.png)](https://github.com/AdrianAntico/TextEngine/blob/main/dev/examples/readme_gallery.py) | [![Exact text](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/witness.png)](https://github.com/AdrianAntico/TextEngine/blob/main/dev/examples/readme_gallery.py) |
| [![Displayed code](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/protocol.png)](https://github.com/AdrianAntico/TextEngine/blob/main/dev/examples/readme_gallery.py) | [![What travels](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/findings.png)](https://github.com/AdrianAntico/TextEngine/blob/main/dev/examples/readme_gallery.py) | [![Scope](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/scope.png)](https://github.com/AdrianAntico/TextEngine/blob/main/dev/examples/readme_gallery.py) |
| [![Ink](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/ink.png)](https://github.com/AdrianAntico/TextEngine/blob/main/dev/examples/readme_gallery.py) | [![Provenance](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/provenance.png)](https://github.com/AdrianAntico/TextEngine/blob/main/dev/examples/readme_gallery.py) | [![Handover](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/handover.png)](https://github.com/AdrianAntico/TextEngine/blob/main/dev/examples/readme_gallery.py) |

## Limits

TextEngine does not estimate, round, or invent a confidence interval. Code on the page is displayed and is not executed. Export writes HTML, or PPTX when `textengine-py[slides]` is installed. It does not write a Word document.

## License

[TextEngine on GitHub](https://github.com/AdrianAntico/TextEngine) is available under the [Apache License, Version 2.0](https://github.com/AdrianAntico/TextEngine/blob/main/LICENSE).
