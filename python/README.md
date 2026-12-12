# TextEngine

A field note for people who need the number, the unit, and the source to stay together. R and Python are both version 2.2.0.

[![A TextEngine field note: 422.79 ppm, with the supplied uncertainty and the NOAA source](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/hero.png)](https://github.com/AdrianAntico/TextEngine/blob/main/dev/examples/readme_gallery.py)

TextEngine is not on PyPI yet. From a checkout:

```sh
python -m pip install .
```

PowerPoint support is `python -m pip install ".[slides]"`. After the first PyPI release, the install is `pip install textengine`.

## A note in 30 seconds

```python
from textengine import (
    Export, Heading, Metric, Paragraph, Span, Text,
)

note = Text(
    Heading("Field note", level=1),
    Paragraph([
        Span("422.79", bold=True),
        Span(" ppm is the supplied 2024 mean."),
    ]),
    Metric("Signed zero", "-0"),
    title="Observation",
)

Export(note, "field-note.html")
```

Open `field-note.html`. The page shows `-0`, not a float that collapsed the sign.

## Gallery

Each picture is HTML exported by [dev/examples/readme_gallery.py](https://github.com/AdrianAntico/TextEngine/blob/main/dev/examples/readme_gallery.py). Paper is the light default. Ink is the dark theme. Both paint their own background.

| | | |
|---|---|---|
| [![Field note](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/editorial.png)](https://github.com/AdrianAntico/TextEngine/blob/main/dev/examples/readme_gallery.py) | [![Equation](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/equation.png)](https://github.com/AdrianAntico/TextEngine/blob/main/dev/examples/readme_gallery.py) | [![Exact text](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/metric.png)](https://github.com/AdrianAntico/TextEngine/blob/main/dev/examples/readme_gallery.py) |
| [![Code](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/code.png)](https://github.com/AdrianAntico/TextEngine/blob/main/dev/examples/readme_gallery.py) | [![List](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/list.png)](https://github.com/AdrianAntico/TextEngine/blob/main/dev/examples/readme_gallery.py) | [![Quote](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/quote.png)](https://github.com/AdrianAntico/TextEngine/blob/main/dev/examples/readme_gallery.py) |
| [![Ink](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/ink.png)](https://github.com/AdrianAntico/TextEngine/blob/main/dev/examples/readme_gallery.py) | [![Provenance](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/reference.png)](https://github.com/AdrianAntico/TextEngine/blob/main/dev/examples/readme_gallery.py) | |

## Why TextEngine?

- **The characters you supply are the value.** Signed zero stays `-0`, and `1.0000000000000002` is not passed through a binary float.
- **The unit, the uncertainty, and the source sit on the number.** The field note shows 422.79 ppm, the supplied 0.09 ppm, and the NOAA file.
- **Mathematics is typeset, not calculated.** KaTeX draws the expression you wrote.
- **The same constructors run in R and Python.** Both packages are version 2.2.0.
- **A browser page is the default. A slide is optional.** For a deck of shapes, python-pptx is the easier tool. For a Word file, officer is the easier tool.

## How it compares

| | TextEngine | python-pptx | officer |
|---|---|---|---|
| One document in R and Python | Yes | Python | R |
| Unit, uncertainty, and source on the value | Yes | You place each string | You place each string |
| Typeset mathematics in the HTML page | Yes, from the expression you supply | No | No |
| A deck of shapes, pictures, and tables | One component, placed in a frame | The easier tool | The easier R tool, including Word |
| A Word document | No | No | The easier tool |

## Limits

TextEngine does not estimate, round, or invent a confidence interval. Code on the page is displayed and is not executed. Export writes HTML, or PPTX when the slides extra is installed. It does not write a Word document.

[TextEngine on GitHub](https://github.com/AdrianAntico/TextEngine) · [Apache License 2.0](https://github.com/AdrianAntico/TextEngine/blob/main/LICENSE)
