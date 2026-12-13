"""Time TextEngine while it fills a deck, and record the file size.

The harness opens a blank deck, writes one component on each slide with
AddToSlide, then saves once. It does not compare another writer. Results
land in deck-results.json beside this file: versions, bytes, and every run.
"""
from __future__ import annotations

import json
import platform
import sys
import time
from pathlib import Path

from pptx import Presentation

import textengine as te
from textengine.slides import SLIDE_HEIGHT, SLIDE_WIDTH, default_frame

OUT = Path(__file__).resolve().parent / "deck-results.json"
SIZES = (10, 100, 400)
TRIALS = 3


def deck(count):
    presentation = Presentation()
    presentation.slide_width = SLIDE_WIDTH
    presentation.slide_height = SLIDE_HEIGHT
    blank = next(layout for layout in presentation.slide_layouts if layout.name == "Blank")
    frame = default_frame()
    started = time.perf_counter()
    for index in range(count):
        slide = presentation.slides.add_slide(blank)
        note = te.Text(
            te.Heading(f"Reading {index + 1}"),
            te.Paragraph("Supplied line for this slide."),
            title=f"Reading {index + 1}",
        )
        te.AddToSlide(note, slide, frame)
    target = OUT.with_name(f"_deck_{count}.pptx")
    presentation.save(target)
    elapsed = time.perf_counter() - started
    size = target.stat().st_size
    target.unlink()
    return elapsed, size


def main():
    results = {
        "measured": "2026-12-13",
        "what": "One TextEngine component on each slide, then one save.",
        "host": {
            "system": platform.platform(),
            "python": sys.version.split()[0],
            "textengine": te.__dict__.get("__version__", "2.2.0"),
        },
        "runs": [],
    }
    version = Path(__file__).resolve().parents[2] / "pyproject.toml"
    for line in version.read_text(encoding="utf-8").splitlines():
        if line.startswith("version"):
            results["host"]["textengine"] = line.split("=", 1)[1].strip().strip('"')
    for count in SIZES:
        seconds = []
        sizes = []
        for trial in range(TRIALS):
            elapsed, size = deck(count)
            seconds.append(elapsed)
            sizes.append(size)
            results["runs"].append({"slides": count, "trial": trial + 1, "seconds": elapsed, "bytes": size})
            OUT.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
            print(f"{count} trial {trial + 1}: {elapsed:.3f}s {size} bytes", flush=True)
        results.setdefault("summary", []).append({
            "slides": count,
            "seconds": seconds,
            "bytes": sizes,
        })
        OUT.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    print(OUT)


if __name__ == "__main__":
    main()
