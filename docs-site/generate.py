"""Write the Markdown site, nav, and API pages from the example programs and the package."""
from __future__ import annotations

import inspect
import json
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
SITE = Path(__file__).resolve().parent
DOCS = SITE / "docs"
EXAMPLES = SITE / "examples"
REPO = "https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/"

COMPONENTS = [
    ("documents", "Documents", "A document is one component. The blocks stay in the order you pass them."),
    ("slides", "Slides", "The picture is the HTML note. The same program also writes that note as one 16:9 slide, slides.pptx."),
    ("typography", "Typography", "Bold, italic, and code are flags on a span. They do not change the words."),
    ("equations", "Equations", "An equation is the LaTeX you supply, typeset and not evaluated."),
    ("code", "Code blocks", "A code block keeps the source text and names the language."),
    ("metrics", "Metrics", "A metric prints one supplied value, a unit, an uncertainty string, and a source."),
    ("layouts", "Layouts", "Headings, lists, quotations, and disclosures are blocks in the same component."),
    ("themes", "Themes", "Paper is the light surface. Ink is the dark surface. The words stay."),
]

OPTIONS = {
    "field-note": [
        "Text accepts strings and blocks. A string becomes a paragraph.",
        "Export writes HTML when the path ends in .html.",
        "The default surface is paper. Pass ThemeParams(mode=\"ink\") for the dark surface.",
    ],
    "documents": [
        "Heading, Paragraph, Metric, and Reference are blocks in one component.",
        "Reference takes a label, the text you supply, and an http or https URL. It does not fetch the page.",
        "The title is the component title. It is not copied from the first heading.",
    ],
    "slides": [
        "A .pptx path writes one slide. A longer deck is a series of AddToSlide calls.",
        "AddToSlide does not add slides or change the slide size.",
        "Install the slides extra with textengine-py[slides]. Import the package as textengine.",
        "PptxFrameParams is the box in English Metric Units. Integers only.",
    ],
    "typography": [
        "Span flags are bold, italic, underline, strike, code, superscript, and subscript.",
        "StyleParams on a span overrides the component typography for that span.",
        "TypographyParams sets the component defaults. It does not restyle one word.",
    ],
    "equations": [
        "inline=False is a block equation. inline=True sits in a paragraph.",
        "The LaTeX is typeset. It is not calculated.",
        "A component that contains an equation keeps the math fonts in the HTML file.",
    ],
    "code": [
        "language is plaintext, python, r, javascript, json, sql, or bash.",
        "The text is stored as written. It is not executed.",
    ],
    "metrics": [
        "label, value, unit, uncertainty, and source are strings.",
        "The value is not rounded and the uncertainty is not turned into an interval.",
        "This page reads the last row of the NOAA annual file. The number on the page is that row.",
    ],
    "layouts": [
        "List items are strings or blocks. ordered=True numbers them.",
        "Quote takes a list of blocks. A bare string is rejected.",
        "Disclosure takes a summary and the blocks inside it.",
    ],
    "themes": [
        "ThemeParams mode is paper or ink.",
        "accent is an optional six-digit hex color.",
        "The theme changes the surface. It does not change the words.",
    ],
    "save": [
        "Save writes the component as JSON. Open reads that file back.",
        "The picture is the component after Open, exported to HTML.",
        "A browser edit is not in the file until that browser save has written it.",
    ],
    "paper": [
        "mode=\"paper\" is the default light surface.",
        "The same build() call with mode=\"ink\" is the dark surface.",
    ],
    "ink": [
        "mode=\"ink\" is the dark surface.",
        "Ink does not change metrics, equations, or the supplied words.",
    ],
}


def read_example(stem):
    python = (EXAMPLES / f"{stem}.py").read_text(encoding="utf-8")
    r = (EXAMPLES / f"{stem}.R").read_text(encoding="utf-8")
    return python.strip("\n"), r.strip("\n")


def tabs(python, r, stem):
    def one(label, lang, source, name):
        body = "\n".join(("    " + line) if line else "" for line in source.splitlines())
        return (
            f'=== "{label}"\n\n'
            f"    ```{lang}\n{body}\n    ```\n\n"
            f"    [Download the {label} program]({REPO}{name})\n"
        )
    return one("R", "r", r, f"{stem}.R") + "\n" + one("Python", "python", python, f"{stem}.py")


def shot(title, image, depth, live):
    prefix = "../" * depth
    lines = []
    if live:
        lines.append(f'<iframe class="live" src="{prefix}live/{live}" title="{title}"></iframe>')
        lines.append("")
    lines.append(f'![{title}]({prefix}images/{image}){{.shot}}')
    return "\n".join(lines)


def article(title, lede, image, live, stem, depth, options):
    python, r = read_example(stem)
    body = [f"# {title}", "", lede, "", shot(title, image, depth, live), "", tabs(python, r, stem), "", "## Options that matter", ""]
    body.extend(f"- {item}" for item in options)
    body.append("")
    return "\n".join(body)


def scale_facts():
    path = ROOT / "dev" / "tools" / "deck-results.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    rows = []
    for item in data["summary"]:
        pairs = sorted(zip(item["seconds"], item["bytes"]))
        median, size = pairs[len(pairs) // 2]
        rows.append((item["slides"], median, size))
    return data, rows


def scale_markdown():
    data, rows = scale_facts()
    headline = next(row for row in rows if row[0] == 400)
    lines = [
        "# Built for big jobs",
        "",
        f"A {headline[0]}-slide deck took {headline[1]:.2f} seconds. The file was {headline[2] / 1_000_000:.2f} MB.",
        "",
        "Each slide is one heading and one paragraph, written with AddToSlide, then the deck is saved once. The clock includes building the component. The same machine recorded three runs at each size. The table shows the middle run.",
        "",
        "| Slides | Seconds | File, MB |",
        "|---:|---:|---:|",
    ]
    for slides, seconds, size in rows:
        lines.append(f"| {slides} | {seconds:.2f} | {size / 1_000_000:.2f} |")
    lines += [
        "",
        "The host, the three runs, and the byte counts are in [deck-results.json](https://github.com/AdrianAntico/TextEngine/blob/main/dev/tools/deck-results.json).",
        "",
        f"Measured on {data['host']['system']}. Python {data['host']['python']}. TextEngine {data['host']['textengine']}.",
        "",
    ]
    return "\n".join(lines)


def python_reference():
    import textengine
    lines = ["# Python reference", "", "Generated from the installed package. Each heading is the callable and its signature.", ""]
    for name in textengine.__all__:
        fn = getattr(textengine, name)
        lines += [f"## {name}", "", "```python", name + str(inspect.signature(fn)), "```", "", inspect.getdoc(fn) or "", ""]
    return "\n".join(lines)


def rd_usage(text):
    marker = "\\usage{"
    start = text.find(marker)
    if start < 0:
        return ""
    depth = 1
    chars = []
    for ch in text[start + len(marker):]:
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                break
        chars.append(ch)
    return " ".join("".join(chars).split())


def r_reference():
    lines = ["# R reference", "", "Generated from the Rd files in `man/`. The usage line is the call. The full help page is built with the site.", ""]
    for path in sorted((ROOT / "man").glob("*.Rd")):
        usage = rd_usage(path.read_text(encoding="utf-8"))
        lines += [f"## {path.stem}", ""]
        if usage:
            lines += ["```r", usage, "```", ""]
        lines += [f"[Full text](../rd/{path.stem}.html)", ""]
    return "\n".join(lines)


def real_world():
    items = [
        ("rw-co2", "Annual carbon dioxide", "The last row of the NOAA global annual file, with the uncertainty that file supplies."),
        ("rw-mlo", "Mauna Loa, month by month", "The last published months at Mauna Loa, as a list."),
        ("rw-temperature", "Global temperature anomaly", "The last complete annual anomaly in the NASA GISTEMP file."),
        ("rw-treasury", "Two Treasury yields", "The latest published two-year and ten-year prints, and their difference as stored in the snapshot."),
        ("rw-unemployment", "Unemployment rate", "The latest rate in the snapshot, already expressed in percent."),
        ("rw-earthquakes", "Earthquakes of magnitude 6 and over", "The strongest event in the USGS extract, then the next four."),
        ("rw-population", "One country's population", "The United States population published for 2024. No region total is added."),
        ("rw-gdp", "One country's GDP", "The United States 2024 GDP published in current US dollars."),
        ("rw-prices", "Consumer price index", "The latest monthly index in the snapshot."),
        ("rw-briefing", "A one-page briefing", "Carbon dioxide, the temperature anomaly, and the unemployment rate on one page."),
    ]
    lines = [
        "# Real-world notes",
        "",
        "Ten notes built from the files in `real-world-gallery/data/`. The programs read those files. They do not download anything. Sources, licenses, and the retrieval date are in [SOURCES.md](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/real-world-gallery/SOURCES.md).",
        "",
    ]
    for slug, title, lede in items:
        lines += [f"## {title}", "", lede, "", shot(title, f"{slug}.png", 1, f"{slug}.html"), "", tabs(*read_example(slug), slug), ""]
    return "\n".join(lines)


def overview():
    lines = ["# Gallery", "", "Each picture is the HTML file written by the program on that page.", ""]
    for slug, title, lede in COMPONENTS:
        image = "theme-paper.png" if slug == "themes" else f"{slug}.png"
        live = "theme-paper.html" if slug == "themes" else f"{slug}.html"
        lines += [f"## {title}", "", lede, "", f"[Open {title}](../components/{slug}.md)", "", shot(title, image, 1, live), ""]
    lines += ["## Real measurements", "", "[Ten notes from public data](real-world.md)", ""]
    return "\n".join(lines)


def index():
    why = (SITE / "why.md").read_text(encoding="utf-8").strip()
    return "\n".join([
        "# TextEngine",
        "",
        "Build the same note in R and Python. Send it as HTML, or as one slide.",
        "",
        shot("Field note", "field-note.png", 0, "field-note.html"),
        "",
        "[Build this note in R](start/r.md) · [Build it in Python](start/python.md)",
        "",
        why,
        "",
        "## A note in 30 seconds",
        "",
        tabs(*read_example("field-note"), "field-note"),
        "",
        "## Real measurements",
        "",
        "The gallery uses files retrieved on 13 December 2026. [Open the ten notes](gallery/real-world.md).",
        "",
        shot("Annual carbon dioxide", "rw-co2.png", 0, "rw-co2.html"),
        "",
    ])


def start(language):
    other = "R" if language == "Python" else "Python"
    other_href = "r.md" if language == "Python" else "python.md"
    install = {
        "Python": "Python 3.10 or newer. From a checkout, `python -m pip install \".[slides]\"`. The distribution name is `textengine-py`. Import it as `textengine`. Version 2.2.0.",
        "R": "Install the package from this repository. Slide export uses the Python package, so install `textengine-py[slides]` and set `TEXTENGINE_PYTHON` to that interpreter.",
    }[language]
    return "\n".join([
        f"# Getting started in {language}",
        "",
        install,
        "",
        f"The other language is the [{other} guide]({other_href}). The program below is the same note.",
        "",
        shot("Field note", "field-note.png", 1, "field-note.html"),
        "",
        tabs(*read_example("field-note"), "field-note"),
        "",
        "## Options that matter",
        "",
        *(f"- {item}" for item in OPTIONS["field-note"]),
        "",
        "Open the HTML file beside the program. For a slide, change the path to end in `.pptx` after the slides extra is installed.",
        "",
    ])


def hosts():
    return "\n".join([
        "# R and Python",
        "",
        "The block names match. Each program writes the same field note. Neither program opens the other program's file.",
        "",
        shot("Field note", "field-note.png", 1, "field-note.html"),
        "",
        tabs(*read_example("field-note"), "field-note"),
        "",
        "## Options that matter",
        "",
        *(f"- {item}" for item in OPTIONS["field-note"]),
        "",
    ])


def documents():
    pages = {}
    pages["index.md"] = index()
    pages["start/r.md"] = start("R")
    pages["start/python.md"] = start("Python")
    pages["gallery/overview.md"] = overview()
    pages["gallery/real-world.md"] = real_world()
    for slug, title, lede in COMPONENTS:
        image = f"{slug}.png" if slug != "themes" else "theme-paper.png"
        live = f"{slug}.html" if slug != "themes" else "theme-paper.html"
        pages[f"components/{slug}.md"] = article(title, lede, image, live, slug, 1, OPTIONS[slug])
    pages["guides/save.md"] = article(
        "Save and reopen",
        "Save writes the component. Open reads that file. The picture is the reopened note.",
        "save.png", "save.html", "save", 1, OPTIONS["save"],
    )
    pages["guides/scale.md"] = scale_markdown()
    pages["guides/hosts.md"] = hosts()
    pages["themes/paper.md"] = article("paper", "The light surface. It is the default.", "theme-paper.png", "theme-paper.html", "themes", 1, OPTIONS["paper"])
    pages["themes/ink.md"] = article("ink", "The dark surface. The words are the ones in the program.", "theme-ink.png", "theme-ink.html", "themes", 1, OPTIONS["ink"])
    pages["reference/python.md"] = python_reference()
    pages["reference/r.md"] = r_reference()
    limits = (SITE / "limits.md").read_text(encoding="utf-8")
    pages["limitations.md"] = limits if limits.startswith("# ") else "# Limitations\n\n" + limits
    return pages


def navigation():
    return [
        {"Home": "index.md"},
        {"Getting started": [{"R": "start/r.md"}, {"Python": "start/python.md"}]},
        {"Gallery": [{"Overview": "gallery/overview.md"}, {"Real-world data": "gallery/real-world.md"}]},
        {"Components": [{title: f"components/{slug}.md"} for slug, title, _ in COMPONENTS]},
        {"Guides": [
            {"Save and reopen": "guides/save.md"},
            {"Built for big jobs": "guides/scale.md"},
            {"R and Python": "guides/hosts.md"},
        ]},
        {"Themes": [{"paper": "themes/paper.md"}, {"ink": "themes/ink.md"}]},
        {"Reference": [{"R": "reference/r.md"}, {"Python": "reference/python.md"}]},
        {"Limitations": "limitations.md"},
    ]


def emit(check):
    pages = documents()
    nav = yaml.safe_dump(navigation(), sort_keys=False, allow_unicode=True)
    planned = {DOCS / path: text if text.endswith("\n") else text + "\n" for path, text in pages.items()}
    planned[SITE / "nav.yml"] = nav if nav.endswith("\n") else nav + "\n"
    if check:
        drifted = []
        for path, text in planned.items():
            current = path.read_text(encoding="utf-8") if path.is_file() else None
            if current != text:
                drifted.append(str(path.relative_to(ROOT)))
        if drifted:
            raise SystemExit("docs drift:\n" + "\n".join(drifted))
        print(f"{len(planned)} generated files match")
        return
    for path, text in planned.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
    print(f"wrote {len(planned)} files")


if __name__ == "__main__":
    emit("--check" in sys.argv)
