"""Write the Markdown site, nav, and API pages from the example programs and the package."""
from __future__ import annotations

import inspect
import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
SITE = Path(__file__).resolve().parent
DOCS = SITE / "docs"
EXAMPLES = SITE / "examples"
REPO = "https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/"

COMPONENTS = [
    ("documents", "Documents", "Write a page: a heading, the paragraph, a figure, and the source, in the order you pass them."),
    ("slides", "Slides", "Send the 2025 global mean, 425.63 ppm, as HTML and as one 16:9 slide named slides.pptx."),
    ("typography", "Typography", "Set any word in bold, italic, or code."),
    ("equations", "Equations", "Typeset the LaTeX you write, as its own block or inside a sentence."),
    ("code", "Code blocks", "Show the source on the page and name the language."),
    ("metrics", "Metrics", "Print one figure with its unit, its uncertainty, and its source."),
    ("layouts", "Layouts", "Add a heading, a list, a quotation, or a disclosure."),
    ("themes", "Themes", "Choose paper or ink. The words on the page stay the words you wrote."),
]

OPTIONS = {
    "field-note": [
        "Text accepts strings and blocks. A string becomes a paragraph.",
        "Export writes HTML when the path ends in .html.",
        "The default surface is paper. Pass ThemeParams(mode=\"ink\") for the dark surface.",
    ],
    "rw-briefing": [
        "The three figures are the published values: 425.63 ppm for 2025, 1.19 degrees Celsius for 2025, and 4.0 percent on 2026-11-01.",
        "Export writes rw-briefing.html.",
        "TypographyParams(max_width=960) sets the column.",
        "The surface is paper.",
    ],
    "documents": [
        "Heading, Paragraph, Metric, and Reference are blocks in one component.",
        "Reference takes a label, the text you supply, and an http or https URL.",
        "The title is the component title.",
    ],
    "slides": [
        "A .pptx path writes one slide. A longer deck is a series of AddToSlide calls into a deck you already opened.",
        "Install the slides extra with textengine-py[slides]. Import the package as textengine.",
        "PptxFrameParams is the box in English Metric Units. Integers only.",
    ],
    "typography": [
        "Span flags are bold, italic, underline, strike, code, superscript, and subscript.",
        "StyleParams on a span overrides the component typography for that span.",
        "TypographyParams sets the component defaults.",
    ],
    "equations": [
        "inline=False is a block equation. inline=True sits in a paragraph.",
        "The LaTeX is typeset on the page.",
        "A component that contains an equation keeps the math fonts in the HTML file.",
    ],
    "code": [
        "language is plaintext, python, r, javascript, json, sql, or bash.",
        "The text is stored as written and shown with that language.",
    ],
    "metrics": [
        "label, value, unit, uncertainty, and source are strings.",
        "This page reads the last row of the NOAA annual file. The number on the page is 425.63 ppm for 2025, with uncertainty 0.05.",
    ],
    "layouts": [
        "List items are strings or blocks. ordered=True numbers them.",
        "Quote takes a list of blocks. A bare string is rejected.",
        "Disclosure takes a summary and the blocks inside it.",
    ],
    "themes": [
        "ThemeParams mode is paper or ink.",
        "accent is an optional six-digit hex color.",
        "The theme changes the surface. The words stay the words in the program.",
    ],
    "save": [
        "Save writes the component as JSON. Open reads that file back.",
        "The picture is the component after Open, exported to HTML.",
        "A browser edit reaches the file when that browser save writes it.",
    ],
    "paper": [
        "mode=\"paper\" is the default light surface.",
        "The same build() call with mode=\"ink\" is the dark surface.",
    ],
    "ink": [
        "mode=\"ink\" is the dark surface.",
        "The metrics, the equations, and the words stay as written.",
    ],
}


def read_example(stem):
    python = (EXAMPLES / f"{stem}.py").read_text(encoding="utf-8")
    r = (EXAMPLES / f"{stem}.R").read_text(encoding="utf-8")
    return python.strip("\n"), r.strip("\n")


def present_r(source):
    """Show the note. The download link keeps the script's path finder."""
    lines = source.splitlines()
    out = []
    index = 0
    while index < len(lines):
        if lines[index].startswith("args <- commandArgs"):
            index += 1
            while index < len(lines) and (lines[index].startswith("match <-") or lines[index].startswith("here <-")):
                index += 1
            if index < len(lines) and lines[index].startswith("read_rows <-"):
                index += 1
                while index < len(lines) and lines[index] != "}":
                    index += 1
                index += 1
            elif index < len(lines) and "file.path(here," in lines[index]:
                found = re.search(r'"([^"]+\.csv)"', lines[index])
                name = found.group(1) if found else "data.csv"
                out.append(f'path <- "{name}"')
                index += 1
            if index < len(lines) and lines[index].strip() == "":
                index += 1
            continue
        line = re.sub(
            r'read_rows\("([^"]+)"\)',
            r'utils::read.csv("\1", colClasses = "character")',
            lines[index],
        )
        out.append(line)
        index += 1
    return "\n".join(out).strip("\n")


def present_python(source):
    """Show the note. The download link keeps the script's path finder."""
    csv_name = None
    for line in source.splitlines():
        found = re.search(r'"([^"/]+\.csv)"', line)
        if "real-world-gallery" in line and found:
            csv_name = found.group(1)
            break
    if csv_name is None:
        return source.strip("\n")
    lines = source.splitlines()
    out = []
    index = 0
    while index < len(lines):
        line = lines[index]
        if line.startswith("from pathlib import Path"):
            index += 1
            continue
        if line.startswith("def load("):
            index += 1
            while index < len(lines) and (lines[index].startswith(" ") or lines[index].strip() == ""):
                index += 1
            continue
        if "real-world-gallery" in line and ".csv" in line:
            index += 1
            continue
        if line.strip() == "last = load()":
            out.append(f'with open("{csv_name}", encoding="utf-8", newline="") as handle:')
            out.append("    last = list(csv.DictReader(handle))[-1]")
            index += 1
            continue
        if "path.open(" in line:
            out.append(line.replace("path.open(", f'open("{csv_name}", ', 1))
            index += 1
            continue
        out.append(line)
        index += 1
    text = "\n".join(out).strip("\n")
    return re.sub(r"\n{3,}", "\n\n", text)


def tabs(python, r, stem):
    def one(label, lang, source, name):
        shown = present_r(source) if lang == "r" else present_python(source)
        body = "\n".join(("    " + line) if line else "" for line in shown.splitlines())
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
        kind = "live tall" if live == "rw-briefing.html" else "live"
        lines.append(f'<iframe class="{kind}" src="{prefix}live/{live}" title="{title}"></iframe>')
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
        "The measured run opens a blank deck and adds one blank slide for each page. AddToSlide writes one heading and one paragraph onto that slide. The deck is saved once. The clock includes building the component. The same machine recorded three runs at each size. The table shows the middle run.",
        "",
        "| Slides | Seconds | File, MB |",
        "|---:|---:|---:|",
    ]
    for slides, seconds, size in rows:
        lines.append(f"| {slides} | {seconds:.2f} | {size / 1_000_000:.2f} |")
    lines += [
        "",
        "The program is [deck_benchmark.py](https://github.com/AdrianAntico/TextEngine/blob/main/dev/tools/deck_benchmark.py). The host, the three runs, and the byte counts are in [deck-results.json](https://github.com/AdrianAntico/TextEngine/blob/main/dev/tools/deck-results.json).",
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
        ("rw-briefing", "A one-page briefing", "425.63 ppm for 2025, NOAA GML, with supplied uncertainty 0.05 ppm. 1.19 degrees Celsius for 2025, NASA GISTEMP. 4.0 percent unemployment on 2026-11-01."),
        ("rw-co2", "Annual carbon dioxide", "2025 annual mean 425.63 ppm, supplied uncertainty 0.05 ppm, NOAA GML."),
        ("rw-temperature", "Global temperature anomaly", "2025 J-D anomaly 1.19 degrees Celsius, NASA GISTEMP."),
        ("rw-treasury", "Two Treasury yields", "2026-12-10: two-year 4.78, ten-year 4.93, spread 0.15."),
        ("rw-earthquakes", "Earthquakes of magnitude 6 and over", "The strongest event in the USGS extract, then the next four."),
        ("rw-gdp", "One country's GDP", "United States, 2024: 29298013000000 current US dollars."),
        ("rw-unemployment", "Unemployment rate", "4.0 percent on 2026-11-01."),
        ("rw-prices", "Consumer price index", "337.196 on 2026-11-01, index level 1982-84=100."),
        ("rw-population", "One country's population", "United States, 2024: 340003797."),
        ("rw-mlo", "Mauna Loa, month by month", "The last published months at Mauna Loa, each as a monthly average in ppm."),
    ]
    lines = [
        "# Real-world notes",
        "",
        "Ten notes built from the files in `real-world-gallery/data/`. The programs read those files. Sources, licenses, and the retrieval date are in [SOURCES.md](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/real-world-gallery/SOURCES.md).",
        "",
    ]
    for slug, title, lede in items:
        lines += [f"## {title}", "", lede, "", shot(title, f"{slug}.png", 1, f"{slug}.html"), "", tabs(*read_example(slug), slug), ""]
    return "\n".join(lines)


def overview():
    lines = ["# Gallery", "", "Each picture is the HTML file written by the program on that page.", ""]
    lines += [
        "## The 2025 briefing",
        "",
        "425.63 ppm, 1.19 degrees Celsius, and 4.0 percent unemployment on one page.",
        "",
        shot("2025 briefing with 425.63 ppm, 1.19 degrees Celsius, and a 4.0 percent unemployment rate", "rw-briefing.png", 1, "rw-briefing.html"),
        "",
        "[Open the briefing](real-world.md) · [Python](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/rw-briefing.py) · [R](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/rw-briefing.R)",
        "",
    ]
    order = ["slides", "code", "metrics", "equations", "themes", "documents", "typography", "layouts"]
    by_slug = {slug: (title, lede) for slug, title, lede in COMPONENTS}
    for slug in order:
        title, lede = by_slug[slug]
        if slug == "themes":
            lines += [
                f"## {title}",
                "",
                lede,
                "",
                f"[Open {title}](../components/{slug}.md) · [Paper](../themes/paper.md) · [Ink](../themes/ink.md) · [Python]({REPO}{slug}.py) · [R]({REPO}{slug}.R)",
                "",
                shot("Paper", "theme-paper.png", 1, "theme-paper.html"),
                "",
                shot("Ink", "theme-ink.png", 1, "theme-ink.html"),
                "",
            ]
            continue
        lines += [f"## {title}", "", lede, "", f"[Open {title}](../components/{slug}.md) · [Python]({REPO}{slug}.py) · [R]({REPO}{slug}.R)", "", shot(title, f"{slug}.png", 1, f"{slug}.html"), ""]
    lines += ["## Real measurements", "", "[Ten notes from public data](real-world.md)", ""]
    return "\n".join(lines)


def index():
    why = (SITE / "why.md").read_text(encoding="utf-8").strip()
    return "\n".join([
        "# TextEngine",
        "",
        "Write the page or the slide in R and in Python, and send the file.",
        "",
        shot("2025 briefing", "rw-briefing.png", 0, "rw-briefing.html"),
        "",
        "425.63 ppm for 2025, NOAA GML, supplied uncertainty 0.05 ppm. 1.19 degrees Celsius for 2025, NASA GISTEMP. 4.0 percent unemployment on 2026-11-01.",
        "",
        "[Build this briefing in R](start/r.md) · [Build it in Python](start/python.md)",
        "",
        why,
        "",
        "## The briefing",
        "",
        tabs(*read_example("rw-briefing"), "rw-briefing"),
        "",
        "The figures are the last rows of files retrieved on 13 December 2026. [Open the ten notes](gallery/real-world.md).",
        "",
    ])


def start(language):
    other = "R" if language == "Python" else "Python"
    other_href = "r.md" if language == "Python" else "python.md"
    install = {
        "Python": "Python 3.10 or newer. `pip install textengine-py`. The slides extra is `pip install textengine-py[slides]`. Import the package as `textengine`. Version 2.2.0.",
        "R": "R 4.5 or 4.6. Version 2.2.0. Slide export uses the Python package, so install `textengine-py[slides]` first.",
    }[language]
    lines = [
        f"# Getting started in {language}",
        "",
        install,
        "",
    ]
    if language == "R":
        lines += [
            "```r",
            'remotes::install_github("AdrianAntico/TextEngine")',
            "",
            'Sys.setenv(TEXTENGINE_PYTHON = "path/to/python")',
            "```",
            "",
            "`TEXTENGINE_PYTHON` is the interpreter that has the slides extra.",
            "",
        ]
    lines += [
        f"The other language is the [{other} guide]({other_href}). The program below is the briefing.",
        "",
        shot("2025 briefing", "rw-briefing.png", 1, "rw-briefing.html"),
        "",
        tabs(*read_example("rw-briefing"), "rw-briefing"),
        "",
        "## Options that matter",
        "",
        *(f"- {item}" for item in OPTIONS["rw-briefing"]),
        "",
        "Open `rw-briefing.html`. For a slide, the [slides page](../components/slides.md) writes `slides.pptx`.",
        "",
    ]
    return "\n".join(lines)


def hosts():
    return "\n".join([
        "# R and Python",
        "",
        "The block names match. Each program writes the same briefing.",
        "",
        shot("2025 briefing", "rw-briefing.png", 1, "rw-briefing.html"),
        "",
        tabs(*read_example("rw-briefing"), "rw-briefing"),
        "",
        "## Options that matter",
        "",
        *(f"- {item}" for item in OPTIONS["rw-briefing"]),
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
        page = article(title, lede, image, live, slug, 1, OPTIONS[slug])
        if slug == "themes":
            paper = shot(title, image, 1, live)
            ink = shot("Ink", "theme-ink.png", 1, "theme-ink.html")
            page = page.replace(paper, paper + "\n\n" + ink + "\n\n[Ink](../themes/ink.md) is the dark surface.", 1)
        pages[f"components/{slug}.md"] = page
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
