"""Native editable PowerPoint text for contract slides/1.

R reaches this module through ``python -m textengine.slides``. The manifest
always records ``executor: python``. This module does not evaluate code or
LaTeX and does not coerce a metric value through float.
"""
from __future__ import annotations

import argparse
import hashlib
import io
import json
import os
import platform
import re
import struct
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

import textengine as te

SLIDE_WIDTH = 12192000
SLIDE_HEIGHT = 6858000
MARGIN = 457200
EMU_PER_PX = 9525
HEADING_EM = {1: 2.5, 2: 1.7, 3: 1.25, 4: 1.1, 5: 0.95, 6: 0.8}
NUMBERING = {
    None: "arabicPeriod",
    "1": "arabicPeriod",
    "a": "alphaLcPeriod",
    "A": "alphaUcPeriod",
    "i": "romanLcPeriod",
    "I": "romanUcPeriod",
}
_GENERIC = {
    "serif": "Georgia",
    "sans-serif": "Calibri",
    "system-ui": "Calibri",
    "ui-sans-serif": "Calibri",
    "monospace": "Consolas",
    "ui-monospace": "Consolas",
}
_ILLEGAL = re.compile(r"[\x00-\x08\x0B\x0C\x0E-\x1F]")
_PAPER = {"paper": "FFFFFF", "ink": "253A46", "muted": "607781", "border": "DCE5E9", "canvas": "F2F6F7", "code_bg": "102C39", "code_fg": "DCECED"}
_INK = {"paper": "10232E", "ink": "E2EDF0", "muted": "A6BDC6", "border": "2B4655", "canvas": "173340", "code_bg": "102C39", "code_fg": "DCECED"}


def _require(component_id="textengine"):
    try:
        import pptx
    except ImportError as error:
        te._slide_fail("SLIDES_UNAVAILABLE", component_id, "python-pptx", "install textengine-py[slides]")
        raise AssertionError("unreachable") from error
    return pptx


# pyproject.toml version of this source. The manifest records the package that
# is executing. importlib.metadata.version lists every installed distribution
# on its first call, and a slide deck does not need that scan.
_PACKAGE_VERSION = "2.2.0"


def _version(distribution, fallback):
    if distribution == "textengine":
        return _PACKAGE_VERSION
    if distribution == "python-pptx":
        return fallback
    try:
        from importlib.metadata import version
        return version(distribution)
    except Exception:
        return fallback


_COMMIT_CACHE = {}


def _read_git_head(root):
    """The checked-out SHA from HEAD. A loose ref does not start git.

    A worktree stores HEAD next to commondir. The branch ref may live in either
    directory. A missing loose ref returns None so the caller can ask git.
    """
    git = root / ".git"
    if git.is_file():
        text = git.read_text(encoding="utf-8").strip()
        if not text.startswith("gitdir:"):
            return None
        git_dir = Path(text.split(":", 1)[1].strip())
        if not git_dir.is_absolute():
            git_dir = (root / git_dir).resolve()
    elif git.is_dir():
        git_dir = git
    else:
        return None
    head = git_dir / "HEAD"
    if not head.is_file():
        return None
    value = head.read_text(encoding="utf-8").strip()
    if not value.startswith("ref:"):
        return value if len(value) == 40 else None
    name = value.split(" ", 1)[1].strip()
    places = [git_dir]
    common = git_dir / "commondir"
    if common.is_file():
        other = Path(common.read_text(encoding="utf-8").strip())
        if not other.is_absolute():
            other = (git_dir / other).resolve()
        places.append(other)
    for place in places:
        ref = place / name
        if not ref.is_file():
            continue
        sha = ref.read_text(encoding="utf-8").strip()
        if len(sha) == 40:
            return sha
    return None


def _commit():
    """The checkout SHA. It does not change during a process, so the ref is read once.

    ``TEXTENGINE_COMMIT`` still wins on every call and is not cached. A loose ref
    is read from disk. git runs only when that ref is absent.
    """
    env = os.environ.get("TEXTENGINE_COMMIT")
    if env:
        return env
    if "sha" in _COMMIT_CACHE:
        return _COMMIT_CACHE["sha"]
    root = Path(__file__).resolve().parents[2]
    sha = _read_git_head(root)
    if sha is None:
        try:
            proc = subprocess.run(["git", "-C", str(root), "rev-parse", "HEAD"], capture_output=True, text=True, timeout=2)
        except (OSError, subprocess.SubprocessError):
            sha = None
        else:
            sha = proc.stdout.strip()
            sha = sha if proc.returncode == 0 and len(sha) == 40 else None
    _COMMIT_CACHE["sha"] = sha
    return sha


def _face(family, default):
    if not isinstance(family, str) or family.strip() in ("", "inherit"):
        return default
    token = family.split(",")[0].strip().strip('"').strip("'")
    mapped = _GENERIC.get(token.lower(), token)
    return mapped or default


def _hex(value):
    return value[1:].upper() if isinstance(value, str) and value.startswith("#") else None


def _xml_text(value, component_id, part):
    if type(value) is not str:
        te._slide_fail("SLIDES_TEXT_XML", component_id, part, "slide text must be a string")
    if _ILLEGAL.search(value):
        te._slide_fail("SLIDES_TEXT_XML", component_id, part, "control characters are not allowed in slide text")
    return value


def _signed_zero(value):
    if type(value) is not str or not value.startswith("-"):
        return False
    body = re.split(r"[eE]", value[1:], maxsplit=1)[0]
    return re.fullmatch(r"0+(?:\.0*)?|\.0+", body) is not None


def _px(value, default):
    if type(value) in (int, float) and value == int(value):
        return float(int(value))
    return float(default)


def _emu(px):
    return max(1, int(round(px * EMU_PER_PX)))


def default_frame():
    return te.PptxFrameParams(MARGIN, MARGIN, SLIDE_WIDTH - 2 * MARGIN, SLIDE_HEIGHT - 2 * MARGIN)


def _image_size(data):
    if data.startswith(b"\x89PNG\r\n\x1a\n") and len(data) >= 24:
        return struct.unpack(">II", data[16:24])
    if data.startswith((b"GIF87a", b"GIF89a")) and len(data) >= 10:
        return struct.unpack("<HH", data[6:10])
    if data.startswith(b"\xff\xd8"):
        return _jpeg_size(data)
    return None


def _jpeg_size(data):
    index = 2
    while index + 8 < len(data):
        if data[index] != 0xFF:
            index += 1
            continue
        marker = data[index + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            height, width = struct.unpack(">HH", data[index + 5:index + 9])
            return width, height
        if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD9:
            index += 2
            continue
        if index + 4 > len(data):
            break
        length = struct.unpack(">H", data[index + 2:index + 4])[0]
        if length < 2:
            break
        index += 2 + length
    return None


def _fit(px_w, px_h, max_w, max_h):
    width = max(1, px_w * EMU_PER_PX)
    height = max(1, px_h * EMU_PER_PX)
    scale = min(max_w / width, max_h / height, 1)
    return max(1, int(width * scale)), max(1, int(height * scale))


def _decode_image(src):
    if not isinstance(src, str) or not src.startswith("data:"):
        return None
    header, _, payload = src.partition(",")
    kind = header[5:].split(";", 1)[0].lower()
    try:
        data = __import__("base64").b64decode(payload, validate=True)
    except Exception:
        return None
    return kind, data


class Planner:
    def __init__(self, document, frame, options):
        self.document = document
        self.frame = frame
        self.options = options
        self.ident = document["id"]
        self.theme = dict(_INK if document["theme"]["mode"] == "ink" else _PAPER)
        accent = _hex(document["theme"].get("accent")) or "087E8B"
        self.theme["accent"] = accent
        typography = document["typography"]
        style = document["style"]
        self.body_face = _face(typography["font_family"], "Georgia")
        if style.get("font_family") not in (None, "inherit"):
            self.body_face = _face(style["font_family"], self.body_face)
        self.body_px = _px(style.get("font_size"), _px(typography["font_size"], 18))
        self.body_leading = style["line_height"] if style.get("line_height") is not None else typography["line_height"]
        self.body_weight = style["font_weight"] if style.get("font_weight") is not None else typography["font_weight"]
        self.body_align = style.get("align") or typography.get("align") or "left"
        self.body_spacing = style["letter_spacing"] if style.get("letter_spacing") is not None else typography.get("letter_spacing") or 0
        self.body_color = _hex(style.get("color")) or self.theme["ink"]
        direction = style.get("direction") if style.get("direction") not in (None, "inherit") else typography.get("direction")
        self.body_rtl = direction == "rtl"
        self.gap = int(round(self.body_px * 0.45 * EMU_PER_PX))
        self.y = frame.top
        self.bottom = frame.top + frame.height
        self.flow_started = False
        self.boxes = []
        self.notes = []
        self.metrics = 0
        self.signed_zero = 0
        self.picture = self._optional_png()
        self.reserve_picture_for_image = False
        self.math_picture = False
        self._document_notes()
        self._reserve_pictures()

    def note(self, text):
        if text not in self.notes:
            self.notes.append(text)

    def _document_notes(self):
        editor = self.document["editor"]
        if editor.get("toolbar") or editor.get("inspector"):
            self.note("editor toolbar and inspector")
        if self.document["animation"].get("enabled"):
            self.note("animation")
        if self.document["typography"].get("fluid"):
            self.note("fluid type size; the slide uses the authored font size")
        if self.document["typography"].get("FontAxisParams"):
            self.note("variable-font axes")
        if self.options.caption:
            self.note("component caption; TextEngine has no component caption and image captions stay with their images")
        self._note_style(self.document["style"])

    def _note_style(self, style):
        if not isinstance(style, dict):
            return
        if style.get("tooltip"):
            self.note("tooltips")
        if style.get("gradient_text") or style.get("gradient_start") or style.get("text_shadow") or style.get("shadow") or (style.get("radius") or 0) > 0:
            self.note("gradient, shadow, and corner radius")
        if (style.get("text_indent") or 0) < 0:
            self.note("negative text indent")

    def _optional_png(self):
        picture = self.options.picture
        if picture is None:
            return None
        path = Path(picture)
        if not path.is_file():
            return None
        data = path.read_bytes()
        if not data.startswith(b"\x89PNG\r\n\x1a\n"):
            return None
        return data

    def _visible_images(self):
        found = []
        def walk(node):
            if not isinstance(node, dict):
                return
            style = node.get("attrs", {}).get("style", {})
            if isinstance(style, dict) and style.get("show") is False:
                return
            if node.get("type") == "image":
                src = node.get("attrs", {}).get("src") or ""
                decoded = _decode_image(src)
                native = decoded is not None and decoded[0] in ("image/png", "image/jpeg", "image/gif") and _image_size(decoded[1])
                if not native:
                    found.append(node.get("attrs", {}).get("id") or "image")
            for child in node.get("content") or []:
                walk(child)
        for block in self.document["content"]["content"]:
            walk(block)
        return found

    def _reserve_pictures(self):
        images = self._visible_images()
        if not images:
            return
        if self.options.fallback == "refuse":
            te._slide_fail("SLIDES_UNSUPPORTED", self.ident, "image " + str(images[0]), "HTTPS and unsupported rasters are not embedded")
        if len(images) > 1:
            te._slide_fail("SLIDES_PICTURE_REQUIRED", self.ident, "image " + str(images[1]), "one caller picture cannot cover every network image")
        if self.picture is None:
            te._slide_fail("SLIDES_PICTURE_REQUIRED", self.ident, "image " + str(images[0]), "a PNG from the engine renderer is required")
        self.reserve_picture_for_image = True

    def build(self):
        if self.document["style"].get("show") is False:
            self.note("hidden content (show is false)")
            return self.boxes
        self._surface()
        if self.options.title and self.document.get("title"):
            self._title()
        blocks = self.document["content"]["content"]
        notes = [node for node in blocks if node.get("type") == "footnote"]
        for node in blocks:
            if node.get("type") != "footnote":
                self._block(node, 0, False, None)
        for node in notes:
            self._block(node, 0, False, None)
        return self.boxes

    def _surface(self):
        fill = _hex(self.document["style"].get("background")) or self.theme["paper"]
        self.boxes.append(self._box("shape", f"TextEngine:{self.ident}:surface", self.frame.left, self.frame.top, self.frame.width, self.frame.height, fill=fill, descr=self._descr(self.document["title"])))

    def _descr(self, specific):
        if self.options.alt_text is not None:
            return _xml_text(self.options.alt_text, self.ident, "alt_text")
        text = specific if isinstance(specific, str) and specific else self.document["title"]
        return _xml_text(text or "", self.ident, "description")

    def _place(self, height, part):
        gap = 0 if not self.flow_started else self.gap
        remaining = self.bottom - self.y
        if gap + height > remaining:
            te._slide_fail("SLIDES_TEXT_OVERFLOW", self.ident, part, f"text needs {gap + height} EMU; frame has {self.frame.height}")
        self.y += gap
        top = self.y
        self.y += height
        self.flow_started = True
        return top

    def _box(self, kind, name, left, top, width, height, paragraphs=None, fill=None, picture=None, descr="", editability="native", fallback_reason=None, value=None, node_type="shape"):
        if left < self.frame.left or top < self.frame.top or left + width > self.frame.left + self.frame.width or top + height > self.frame.top + self.frame.height:
            te._slide_fail("SLIDES_TEXT_OVERFLOW", self.ident, name, f"text needs {width} by {height} EMU; frame has {self.frame.width} by {self.frame.height}")
        obj = {"name": name, "kind": kind, "pptx_type": {"text": "text", "picture": "picture", "line": "rect", "shape": "rect"}.get(kind, kind), "editability": editability, "fallback_reason": fallback_reason}
        if paragraphs is not None:
            obj["text"] = self._text(paragraphs)
        if value is not None:
            obj["value"] = value
        return {"kind": kind, "name": name, "left": int(left), "top": int(top), "width": int(width), "height": int(height), "paragraphs": paragraphs or [], "fill": fill, "picture": picture, "descr": descr, "object": obj, "node_type": node_type}

    def _text(self, paragraphs):
        chunks = []
        for paragraph in paragraphs:
            parts = []
            for run in paragraph["runs"]:
                parts.append("\n" if run.get("break") else run["text"])
            chunks.append("".join(parts))
        return "\n".join(chunks)

    def _hidden(self, node):
        style = node.get("attrs", {}).get("style")
        if isinstance(style, dict) and style.get("show") is False:
            self.note("hidden content (show is false)")
            return True
        return False

    def _block(self, node, level, quote, bullet):
        if self._hidden(node):
            return
        kind = node.get("type")
        if kind == "paragraph":
            self._paragraph(node, level, quote, bullet, "paragraph")
        elif kind == "heading":
            self._heading(node)
        elif kind == "blockquote":
            self.note("blockquote left border")
            for child in node.get("content") or []:
                self._block(child, level, True, None)
        elif kind in ("bulletList", "orderedList"):
            self._list(node, level, quote)
        elif kind == "codeBlock":
            self._code(node)
        elif kind == "blockMath":
            self._math(node)
        elif kind == "metric":
            self._metric(node)
        elif kind == "reference":
            self._reference(node)
        elif kind == "footnote":
            self._footnote(node)
        elif kind == "disclosure":
            self._disclosure(node)
        elif kind == "image":
            self._image(node)
        elif kind == "horizontalRule":
            self._rule(node)
        else:
            te._slide_fail("SLIDES_UNSUPPORTED", self.ident, kind or "node", "this node has no slide mapping")

    def _style(self, node):
        style = node.get("attrs", {}).get("style") or {}
        self._note_style(style)
        face = self.body_face if style.get("font_family") in (None, "inherit") else _face(style.get("font_family"), self.body_face)
        size = _px(style.get("font_size"), self.body_px)
        leading = style["line_height"] if style.get("line_height") is not None else self.body_leading
        weight = style["font_weight"] if style.get("font_weight") is not None else self.body_weight
        align = style.get("align") or self.body_align
        spacing = style["letter_spacing"] if style.get("letter_spacing") is not None else self.body_spacing
        color = _hex(style.get("color")) or self.body_color
        direction = style.get("direction")
        rtl = self.body_rtl if direction in (None, "inherit") else direction == "rtl"
        padding = int(style.get("padding") or 0)
        indent = int(style.get("text_indent") or 0)
        fill = _hex(style.get("background"))
        return {"face": face, "size": size, "leading": leading, "weight": weight, "align": align, "spacing": spacing, "color": color, "rtl": rtl, "padding": max(0, padding), "indent": indent if indent > 0 else 0, "fill": fill}

    def _run(self, text, appearance, **extra):
        size_pt = max(1.0, appearance["size"] * 0.75)
        run = {"text": text, "font": appearance["face"], "size_pt": size_pt, "bold": appearance["weight"] >= 600, "italic": False, "underline": False, "strike": False, "color": appearance["color"], "baseline": None, "hyperlink": None, "highlight": None, "mono": False, "spc": None}
        if appearance["spacing"]:
            run["spc"] = str(int(round(appearance["spacing"] * 0.75 * 100)))
        run.update(extra)
        return run

    def _inline(self, nodes, appearance, part):
        runs = []
        math_node = None
        for node in nodes or []:
            kind = node.get("type")
            if kind == "hardBreak":
                runs.append({"break": True})
                continue
            if kind == "citation":
                label = _xml_text(node.get("attrs", {}).get("label") or "", self.ident, part)
                runs.append(self._run(label, {**appearance, "size": appearance["size"] * 0.8, "weight": 600, "color": self.theme["accent"]}, baseline="30000"))
                continue
            if kind == "inlineMath":
                if math_node is None:
                    math_node = node
                latex = _xml_text(node.get("attrs", {}).get("latex") or "", self.ident, "inlineMath " + str(node.get("attrs", {}).get("id")))
                runs.append(self._run(latex, {**appearance, "size": appearance["size"] * 0.85, "face": "Consolas", "color": self.theme["ink"]}, mono=True))
                continue
            if kind != "text":
                te._slide_fail("SLIDES_UNSUPPORTED", self.ident, kind or "inline", "this inline node has no slide mapping")
            text = _xml_text(node.get("text") or "", self.ident, part)
            marks = {}
            for mark in node.get("marks") or []:
                marks[mark.get("type")] = mark
            local = dict(appearance)
            if "spanStyle" in marks:
                span = marks["spanStyle"].get("attrs", {}).get("style") or {}
                self._note_style(span)
                if span.get("font_family") not in (None, "inherit"):
                    local["face"] = _face(span.get("font_family"), local["face"])
                if span.get("font_size") is not None:
                    local["size"] = _px(span.get("font_size"), local["size"])
                if _hex(span.get("color")):
                    local["color"] = _hex(span.get("color"))
                if span.get("font_weight") is not None:
                    local["weight"] = span["font_weight"]
                if span.get("letter_spacing") is not None:
                    local["spacing"] = span["letter_spacing"]
            extra = {}
            if "bold" in marks:
                local["weight"] = max(local["weight"], 700)
            if "italic" in marks:
                extra["italic"] = True
            if "underline" in marks:
                extra["underline"] = True
            if "strike" in marks:
                extra["strike"] = True
            if "code" in marks:
                self.note("code highlighting colors")
                local["face"] = "Consolas"
                local["size"] = local["size"] * 0.85
                extra["mono"] = True
                extra["highlight"] = self.theme["canvas"]
            if "superscript" in marks:
                local["size"] = local["size"] * 0.7
                extra["baseline"] = "30000"
            if "subscript" in marks:
                local["size"] = local["size"] * 0.7
                extra["baseline"] = "-25000"
            if "link" in marks:
                href = marks["link"].get("attrs", {}).get("href") or ""
                if href.startswith("#"):
                    self.note("fragment links (text only)")
                else:
                    extra["hyperlink"] = href
                    local["color"] = self.theme["accent"]
            runs.append(self._run(text, local, **extra))
        return runs, math_node

    def _count_lines(self, runs, usable):
        lines = 1
        column = 0
        saw_text = False
        for run in runs:
            if run.get("break"):
                lines += 1
                column = 0
                continue
            if run["text"]:
                saw_text = True
            em = run["size_pt"] / 0.75 * EMU_PER_PX
            factor = 0.62 if run.get("mono") else 0.58
            for char in run["text"]:
                width = em if ord(char) > 0x2E80 else em * factor
                if column > 0 and column + width > usable:
                    lines += 1
                    column = 0
                column += width
        if not saw_text and not any(run.get("break") for run in runs):
            return 1
        return max(1, lines)

    def _paragraph_spec(self, runs, appearance, level, quote, bullet):
        if level > 8:
            te._slide_fail("SLIDES_UNSUPPORTED", self.ident, "list", "PowerPoint supports nine numbering levels")
        mar_l = 0
        indent = 0
        if quote:
            mar_l += _emu(appearance["size"])
        if appearance["indent"]:
            mar_l += _emu(appearance["indent"])
        if bullet is not None:
            mar_l += 342900 * (level + 1)
            indent = -171450
        padding = _emu(appearance["padding"]) if appearance["padding"] else 0
        usable = self.frame.width - mar_l - 2 * padding
        if usable <= 0:
            te._slide_fail("SLIDES_TEXT_OVERFLOW", self.ident, "paragraph", f"text needs more than {self.frame.width} EMU of width; frame has {self.frame.width}")
        lines = self._count_lines(runs, usable)
        size_pt = max([run["size_pt"] for run in runs if not run.get("break")] or [appearance["size"] * 0.75])
        line_emu = max(1, int(round(size_pt / 0.75 * appearance["leading"] * EMU_PER_PX)))
        height = lines * line_emu + 2 * padding
        spec = {"runs": runs, "align": appearance["align"], "rtl": appearance["rtl"], "line_height": appearance["leading"], "lvl": level if bullet is not None else None, "mar_l": mar_l, "indent": indent, "bullet": bullet, "padding": padding}
        return spec, height

    def _add_text(self, name, paragraphs, heights, fill, descr, kind, node_type, value=None, editability="native", fallback_reason=None):
        height = sum(heights)
        top = self._place(height, name)
        self.boxes.append(self._box(kind, name, self.frame.left, top, self.frame.width, height, paragraphs=paragraphs, fill=fill, descr=descr, editability=editability, fallback_reason=fallback_reason, value=value, node_type=node_type))

    def _paragraph(self, node, level, quote, bullet, node_type):
        appearance = self._style(node)
        if quote and not _hex(node.get("attrs", {}).get("style", {}).get("color")):
            appearance["color"] = self.theme["muted"]
        runs, math_node = self._inline(node.get("content") or [], appearance, node_type + " " + str(node["attrs"]["id"]))
        spec, height = self._paragraph_spec(runs, appearance, level, quote, bullet)
        name = f"TextEngine:{self.ident}:{node_type}:{node['attrs']['id']}"
        self._add_text(name, [spec], [height], appearance["fill"], self._descr(self.document["title"]), "text", node_type)
        if math_node is not None:
            self._place_math_picture(math_node)

    def _heading(self, node):
        appearance = self._style(node)
        level = int(node["attrs"]["level"])
        if node.get("attrs", {}).get("style", {}).get("font_size") is None:
            appearance["size"] = self.body_px * HEADING_EM[level]
        if node.get("attrs", {}).get("style", {}).get("font_family") in (None, "inherit"):
            appearance["face"] = "Calibri"
        if node.get("attrs", {}).get("style", {}).get("line_height") is None:
            appearance["leading"] = 1.12
        if node.get("attrs", {}).get("style", {}).get("font_weight") is None:
            appearance["weight"] = 700
        runs, math_node = self._inline(node.get("content") or [], appearance, "heading " + str(node["attrs"]["id"]))
        for run in runs:
            if not run.get("break"):
                run["bold"] = True
        spec, height = self._paragraph_spec(runs, appearance, 0, False, None)
        name = f"TextEngine:{self.ident}:heading:{node['attrs']['id']}"
        self._add_text(name, [spec], [height], appearance["fill"], self._descr(self.document["title"]), "text", "heading")
        if math_node is not None:
            self._place_math_picture(math_node)

    def _list(self, node, level, quote):
        ordered = node["type"] == "orderedList"
        number = int(node["attrs"].get("start") or 1) if ordered else 1
        scheme = NUMBERING.get(node["attrs"].get("type"), "arabicPeriod") if ordered else None
        for item in node.get("content") or []:
            if self._hidden(item):
                if ordered:
                    number += 1
                continue
            first = True
            for child in item.get("content") or []:
                bullet = None
                if first and child.get("type") == "paragraph":
                    bullet = {"kind": "char"} if not ordered else {"kind": "auto", "scheme": scheme, "start": number}
                    first = False
                    self._block(child, level, quote, bullet)
                else:
                    nested = level + 1 if child.get("type") in ("bulletList", "orderedList") else level
                    self._block(child, nested, quote, None)
            if ordered:
                number += 1

    def _code(self, node):
        self.note("code highlighting colors")
        appearance = self._style(node)
        appearance.update(face="Consolas", size=13 if node.get("attrs", {}).get("style", {}).get("font_size") is None else appearance["size"], leading=1.7 if node.get("attrs", {}).get("style", {}).get("line_height") is None else appearance["leading"], color=self.theme["code_fg"])
        text = "".join(child.get("text") or "" for child in node.get("content") or [])
        _xml_text(text, self.ident, "codeBlock " + str(node["attrs"]["id"]))
        lines = text.split("\n") or [""]
        paragraphs = []
        heights = []
        for line in lines:
            runs = [self._run(line, appearance, mono=True)]
            spec, height = self._paragraph_spec(runs, appearance, 0, False, None)
            paragraphs.append(spec)
            heights.append(height)
        name = f"TextEngine:{self.ident}:codeBlock:{node['attrs']['id']}"
        self._add_text(name, paragraphs, heights, self.theme["code_bg"], self._descr(self.document["title"]), "text", "codeBlock")

    def _place_math_picture(self, node):
        if self.math_picture or self.reserve_picture_for_image or self.options.fallback == "refuse" or self.picture is None:
            self.note("KaTeX rendering; OMML conversion")
            return
        self.math_picture = True
        ident = node.get("attrs", {}).get("id") or "math"
        kind = "inlineMath" if node.get("type") == "inlineMath" else "blockMath"
        size = _image_size(self.picture)
        if not size:
            te._slide_fail("SLIDES_PICTURE_REQUIRED", self.ident, kind + " " + str(ident), "a PNG from the engine renderer is required")
        remaining = self.bottom - self.y - (self.gap if self.flow_started else 0)
        if remaining <= 0:
            te._slide_fail("SLIDES_TEXT_OVERFLOW", self.ident, kind + " " + str(ident), f"text needs a picture; frame has {self.frame.height}")
        width, height = _fit(size[0], size[1], self.frame.width, remaining)
        top = self._place(height, kind + " " + str(ident))
        name = f"TextEngine:{self.ident}:{kind}:{ident}:katex"
        reason = "KaTeX render supplied by the caller; OMML conversion is outside v1"
        self.boxes.append(self._box("picture", name, self.frame.left, top, width, height, picture=self.picture, descr=self._descr(self.document["title"]), editability="fallback-picture", fallback_reason=reason, node_type=kind))

    def _math(self, node):
        appearance = self._style(node)
        appearance.update(face="Consolas", color=self.theme["ink"])
        latex = _xml_text(node["attrs"].get("latex") or "", self.ident, "blockMath " + str(node["attrs"]["id"]))
        runs = [self._run(latex, appearance, mono=True)]
        spec, height = self._paragraph_spec(runs, appearance, 0, False, None)
        name = f"TextEngine:{self.ident}:blockMath:{node['attrs']['id']}"
        self._add_text(name, [spec], [height], appearance["fill"], self._descr(self.document["title"]), "text", "blockMath")
        self._place_math_picture(node)

    def _metric(self, node):
        self.note("metric label uppercase styling and accent bar")
        attrs = node["attrs"]
        value = attrs["value"]
        if type(value) is not str:
            te._slide_fail("SLIDES_TEXT_XML", self.ident, "metric " + str(attrs["id"]), "metric value must stay exact decimal text")
        _xml_text(value, self.ident, "metric " + str(attrs["id"]))
        appearance = self._style(node)
        label = _xml_text(attrs.get("label") or "", self.ident, "metric label")
        unit = _xml_text(attrs.get("unit") or "", self.ident, "metric unit")
        uncertainty = _xml_text(attrs.get("uncertainty") or "", self.ident, "metric uncertainty")
        source = _xml_text(attrs.get("source") or "", self.ident, "metric source")
        runs = []
        if label:
            runs.append(self._run(label + ": ", {**appearance, "size": 11, "face": "Calibri", "weight": 700, "color": self.theme["muted"]}))
        value_size = appearance["size"] if node.get("attrs", {}).get("style", {}).get("font_size") is not None else 28
        runs.append(self._run(value, {**appearance, "size": value_size, "face": "Calibri", "weight": 600, "color": self.theme["accent"]}))
        if unit:
            runs.append(self._run(" " + unit, {**appearance, "size": 18, "face": "Calibri", "color": self.theme["muted"]}))
        if uncertainty:
            runs.append(self._run(" \u00b1 " + uncertainty, {**appearance, "size": 12, "face": "Calibri", "color": self.theme["muted"]}))
        if source:
            runs.append(self._run(" (" + source + ")", {**appearance, "size": 12, "face": "Calibri", "color": self.theme["muted"]}))
        self.metrics += 1
        if _signed_zero(value):
            self.signed_zero += 1
        spec, height = self._paragraph_spec(runs, appearance, 0, False, None)
        name = f"TextEngine:{self.ident}:metric:{attrs['id']}"
        fill = appearance["fill"] or self.theme["canvas"]
        self._add_text(name, [spec], [height], fill, self._descr(label or self.document["title"]), "text", "metric", value=value)

    def _reference(self, node):
        appearance = self._style(node)
        appearance.update(size=12, face="Calibri", color=self.theme["muted"])
        label = _xml_text(node["attrs"].get("label") or "", self.ident, "reference " + str(node["attrs"]["id"]))
        runs = []
        if label:
            runs.append(self._run(label + " ", appearance))
        inline, math_node = self._inline(node.get("content") or [], appearance, "reference " + str(node["attrs"]["id"]))
        runs.extend(inline)
        href = node["attrs"].get("href") or ""
        if href and not href.startswith("#"):
            for run in runs:
                if not run.get("break"):
                    run["hyperlink"] = href
                    run["color"] = self.theme["accent"]
        spec, height = self._paragraph_spec(runs, appearance, 0, False, None)
        name = f"TextEngine:{self.ident}:reference:{node['attrs']['id']}"
        self._add_text(name, [spec], [height], appearance["fill"], self._descr(self.document["title"]), "text", "reference")
        if math_node is not None:
            self._place_math_picture(math_node)

    def _footnote(self, node):
        appearance = self._style(node)
        appearance.update(size=12, face="Calibri", color=self.theme["muted"])
        label = _xml_text(node["attrs"].get("label") or "", self.ident, "footnote " + str(node["attrs"]["id"]))
        runs = []
        if label:
            runs.append(self._run(label + " ", appearance))
        inline, math_node = self._inline(node.get("content") or [], appearance, "footnote " + str(node["attrs"]["id"]))
        runs.extend(inline)
        spec, height = self._paragraph_spec(runs, appearance, 0, False, None)
        name = f"TextEngine:{self.ident}:footnote:{node['attrs']['id']}"
        self._add_text(name, [spec], [height], appearance["fill"], self._descr(self.document["title"]), "text", "footnote")
        if math_node is not None:
            self._place_math_picture(math_node)

    def _disclosure(self, node):
        self.note("disclosure open state")
        self.note("disclosure border")
        appearance = self._style(node)
        summary = _xml_text(node["attrs"].get("summary") or "", self.ident, "disclosure " + str(node["attrs"]["id"]))
        runs = [self._run(summary, {**appearance, "size": 13, "face": "Calibri", "weight": 600, "color": self.theme["accent"]})]
        spec, height = self._paragraph_spec(runs, appearance, 0, False, None)
        name = f"TextEngine:{self.ident}:disclosure:{node['attrs']['id']}"
        self._add_text(name, [spec], [height], appearance["fill"], self._descr(summary or self.document["title"]), "text", "disclosure")
        for child in node.get("content") or []:
            self._block(child, 0, False, None)

    def _image(self, node):
        attrs = node["attrs"]
        part = "image " + str(attrs["id"])
        alt = _xml_text(attrs.get("alt") or "", self.ident, part)
        src = attrs.get("src") or ""
        decoded = _decode_image(src)
        native = None
        if decoded and decoded[0] in ("image/png", "image/jpeg", "image/gif"):
            size = _image_size(decoded[1])
            if size:
                native = (decoded[1], size)
        if native:
            data, size = native
            editability, reason = "native", None
        else:
            if self.picture is None:
                te._slide_fail("SLIDES_PICTURE_REQUIRED", self.ident, part, "a PNG from the engine renderer is required")
            data = self.picture
            size = _image_size(data)
            if not size:
                te._slide_fail("SLIDES_PICTURE_REQUIRED", self.ident, part, "a PNG from the engine renderer is required")
            editability = "fallback-picture"
            reason = "HTTPS or unsupported raster is not retrieved; caller picture used"
        remaining = self.bottom - self.y - (self.gap if self.flow_started else 0)
        width, height = _fit(size[0], size[1], self.frame.width, max(1, remaining))
        if height > remaining:
            te._slide_fail("SLIDES_TEXT_OVERFLOW", self.ident, part, f"text needs {height} EMU; frame has {self.frame.height}")
        top = self._place(height, part)
        name = f"TextEngine:{self.ident}:image:{attrs['id']}"
        self.boxes.append(self._box("picture", name, self.frame.left, top, width, height, picture=data, descr=self._descr(alt), editability=editability, fallback_reason=reason, node_type="image"))
        caption = _xml_text(attrs.get("caption") or "", self.ident, part + " caption")
        if caption:
            appearance = self._style(node)
            appearance.update(size=12, face="Calibri", color=self.theme["muted"])
            runs = [self._run(caption, appearance)]
            spec, cap_height = self._paragraph_spec(runs, appearance, 0, False, None)
            self._add_text(name + ":caption", [spec], [cap_height], None, self._descr(caption), "text", "caption")

    def _rule(self, node):
        height = EMU_PER_PX
        name = f"TextEngine:{self.ident}:horizontalRule:{node['attrs']['id']}"
        top = self._place(height, name)
        color = _hex(node.get("attrs", {}).get("style", {}).get("color")) or self.theme["border"]
        self.boxes.append(self._box("line", name, self.frame.left, top, self.frame.width, height, fill=color, descr=self._descr(self.document["title"]), node_type="horizontalRule"))

    def _title(self):
        title = _xml_text(self.document["title"], self.ident, "title")
        appearance = {"face": "Calibri", "size": self.body_px * HEADING_EM[1], "leading": 1.12, "weight": 700, "align": self.body_align, "spacing": 0, "color": self.body_color, "rtl": self.body_rtl, "padding": 0, "indent": 0, "fill": None}
        runs = [self._run(title, appearance)]
        runs[0]["bold"] = True
        spec, height = self._paragraph_spec(runs, appearance, 0, False, None)
        self._add_text(f"TextEngine:{self.ident}:title", [spec], [height], None, self._descr(title), "text", "title")


def _manifest(document, options, planner, slide_index, objects, part):
    raw = (json.dumps(document, ensure_ascii=False, allow_nan=False, indent=2) + "\n").encode("utf-8")
    digest = hashlib.sha256(raw).hexdigest()
    editabilities = [obj["editability"] for obj in objects] or ["native"]
    if all(item == "native" for item in editabilities):
        editability = "native"
    elif all(item == "fallback-picture" for item in editabilities):
        editability = "fallback-picture"
    else:
        editability = "mixed"
    return {
        "contract": "slides/1",
        "engine": "TextEngine",
        "engine_version": _version("textengine", "2.2.0"),
        "engine_commit": _commit(),
        "executor": "python",
        "python": platform.python_version(),
        "python_pptx": _version("python-pptx", _require(document["id"]).__version__),
        "component_id": document["id"],
        "component_kind": "Text",
        "slide_index": slide_index,
        "frame": {"left": planner.frame.left, "top": planner.frame.top, "width": planner.frame.width, "height": planner.frame.height},
        "objects": objects,
        "editability": editability,
        "numeric": {"exact_values": planner.metrics, "signed_zero": planner.signed_zero, "missing": 0, "workbook_exact": None, "values": "ignored"},
        "values": "ignored",
        "not_represented": planner.notes,
        "sidecar": {"part": part, "document_sha256": digest},
        "_document_bytes": raw,
    }


def _draw(slide, boxes):
    from lxml import etree
    from pptx.dml.color import RGBColor
    from pptx.enum.shapes import MSO_SHAPE
    from pptx.enum.text import MSO_AUTO_SIZE, PP_ALIGN
    from pptx.oxml.ns import qn
    from pptx.util import Emu, Pt
    added = []
    aligns = {"left": PP_ALIGN.LEFT, "center": PP_ALIGN.CENTER, "right": PP_ALIGN.RIGHT, "justify": PP_ALIGN.JUSTIFY}
    try:
        for box in boxes:
            if box["kind"] == "picture":
                shape = slide.shapes.add_picture(io.BytesIO(box["picture"]), Emu(box["left"]), Emu(box["top"]), Emu(box["width"]), Emu(box["height"]))
            elif box["kind"] in ("shape", "line"):
                shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Emu(box["left"]), Emu(box["top"]), Emu(box["width"]), Emu(box["height"]))
                shape.fill.solid()
                shape.fill.fore_color.rgb = RGBColor.from_string(box["fill"])
                shape.line.fill.background()
            else:
                shape = slide.shapes.add_textbox(Emu(box["left"]), Emu(box["top"]), Emu(box["width"]), Emu(box["height"]))
                if box["fill"]:
                    shape.fill.solid()
                    shape.fill.fore_color.rgb = RGBColor.from_string(box["fill"])
                else:
                    shape.fill.background()
                shape.line.fill.background()
                frame = shape.text_frame
                frame.word_wrap = True
                frame.auto_size = MSO_AUTO_SIZE.NONE
                body = frame._txBody.bodyPr
                body.set("anchor", "t")
                padding = str(box["paragraphs"][0]["padding"] if box["paragraphs"] else 0)
                for inset in ("lIns", "tIns", "rIns", "bIns"):
                    body.set(inset, padding)
                for index, spec in enumerate(box["paragraphs"]):
                    paragraph = frame.paragraphs[0] if index == 0 else frame.add_paragraph()
                    _draw_runs(paragraph, spec["runs"], RGBColor, Pt, etree, qn)
                    _draw_paragraph(paragraph, spec, aligns, etree, qn)
            shape.name = box["name"]
            _describe(shape, box["descr"], qn)
            box["shape_id"] = int(shape.shape_id)
            added.append(shape._element)
        return added
    except Exception:
        for element in added:
            parent = element.getparent()
            if parent is not None:
                parent.remove(element)
        raise


def _draw_runs(paragraph, runs, rgb, pt, etree, qn):
    for item in runs:
        if item.get("break"):
            if paragraph.runs:
                target = paragraph.runs[-1]._r
            else:
                run = paragraph.add_run()
                run.text = ""
                target = run._r
            etree.SubElement(target, qn("a:br"))
            continue
        run = paragraph.add_run()
        run.text = item["text"]
        font = run.font
        font.name = item["font"]
        font.size = pt(item["size_pt"])
        font.bold = bool(item.get("bold"))
        font.italic = bool(item.get("italic"))
        if item.get("underline"):
            font.underline = True
        font.color.rgb = rgb.from_string(item["color"])
        rpr = run._r.get_or_add_rPr()
        if item.get("strike"):
            rpr.set("strike", "sngStrike")
        if item.get("baseline"):
            rpr.set("baseline", item["baseline"])
        if item.get("spc"):
            rpr.set("spc", item["spc"])
        for tag in ("a:ea", "a:cs"):
            element = rpr.find(qn(tag))
            if element is None:
                element = etree.SubElement(rpr, qn(tag))
            element.set("typeface", item["font"])
        if item.get("highlight"):
            highlight = etree.Element(qn("a:highlight"))
            color = etree.SubElement(highlight, qn("a:srgbClr"))
            color.set("val", item["highlight"])
            latin = rpr.find(qn("a:latin"))
            if latin is not None:
                latin.addprevious(highlight)
            else:
                rpr.append(highlight)
        if item.get("hyperlink"):
            run.hyperlink.address = item["hyperlink"]


def _draw_paragraph(paragraph, spec, aligns, etree, qn):
    paragraph.alignment = aligns.get(spec["align"], aligns["left"])
    ppr = paragraph._p.get_or_add_pPr()
    if spec.get("rtl"):
        ppr.set("rtl", "1")
    if spec.get("lvl") is not None:
        ppr.set("lvl", str(spec["lvl"]))
    if spec.get("mar_l"):
        ppr.set("marL", str(int(spec["mar_l"])))
    if spec.get("indent"):
        ppr.set("indent", str(int(spec["indent"])))
    spacing = etree.Element(qn("a:lnSpc"))
    percent = etree.SubElement(spacing, qn("a:spcPct"))
    percent.set("val", str(int(round(spec["line_height"] * 100000))))
    ppr.insert(0, spacing)
    bullet = spec.get("bullet")
    if not bullet:
        return
    elements = []
    if bullet["kind"] == "char":
        font = etree.Element(qn("a:buFont"))
        font.set("typeface", "Arial")
        char = etree.Element(qn("a:buChar"))
        char.set("char", "\u2022")
        elements = [font, char]
    else:
        auto = etree.Element(qn("a:buAutoNum"))
        auto.set("type", bullet["scheme"])
        auto.set("startAt", str(int(bullet["start"])))
        elements = [auto]
    anchor = ppr.find(qn("a:defRPr"))
    for element in elements:
        if anchor is not None:
            anchor.addprevious(element)
        else:
            ppr.append(element)


def _describe(shape, text, qn):
    if not text:
        return
    element = shape._element.find(".//" + qn("p:cNvPr"))
    if element is not None:
        element.set("descr", text)


def _group(slide, elements, name, descr):
    if len(elements) < 2:
        return None
    from lxml import etree
    from pptx.oxml.ns import qn
    from pptx.oxml.shapes.groupshape import CT_GroupShape
    tree = slide.shapes._spTree
    group_id = tree.max_shape_id + 1
    group = CT_GroupShape.new_grpSp(group_id, name)
    tree.insert_element_before(group, "p:extLst")
    for element in elements:
        parent = element.getparent()
        if parent is not None:
            parent.remove(element)
        group.append(element)
    group.recalculate_extents()
    cnv = group.find(".//" + qn("p:cNvPr"))
    if cnv is not None and descr:
        cnv.set("descr", descr)
    return group_id


def _embed(presentation, raw, digest):
    from pptx.opc.constants import RELATIONSHIP_TYPE as RT
    from pptx.opc.package import Part
    from pptx.opc.packuri import PackURI
    package = presentation.part.package
    names = {str(part.partname) for part in package.iter_parts()}
    number = 1
    while f"/customXml/item{number}.xml" in names:
        number += 1
    partname = PackURI(f"/customXml/item{number}.xml")
    escaped = raw.decode("utf-8").replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        f'<textEngineDocument xmlns="https://textengine.dev/ns/slides/1" contract="slides/1" sha256="{digest}">{escaped}</textEngineDocument>'
    ).encode("utf-8")
    part = Part(partname, "application/xml", package, xml)
    presentation.part.relate_to(part, RT.CUSTOM_XML)
    return str(partname)


def _slide_index(slide, ident):
    slides = slide.part.package.presentation_part.presentation.slides
    partname = slide.part.partname
    for index, candidate in enumerate(slides):
        if candidate.part.partname == partname:
            return index
    te._slide_fail("SLIDES_TARGET", ident, "slide", "the slide is not in its presentation")


def _atomic_replace(path, writer):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary = tempfile.mkstemp(prefix=".textengine-slides-", suffix=path.suffix, dir=str(path.parent))
    os.close(fd)
    try:
        writer(temporary)
        os.replace(temporary, path)
    except Exception:
        if os.path.exists(temporary):
            os.remove(temporary)
        raise
    return path


def _write(document, slide, frame, options, slide_index):
    planner = Planner(document, frame, options)
    planner.build()
    elements = _draw(slide, planner.boxes)
    objects = []
    group_id = _group(slide, elements, f"TextEngine:{document['id']}:component", planner._descr(document["title"]))
    if group_id is not None:
        objects.append({"shape_id": group_id, "name": f"TextEngine:{document['id']}:component", "kind": "group", "pptx_type": "group", "editability": "native", "fallback_reason": None})
    for box in planner.boxes:
        obj = dict(box["object"])
        obj["shape_id"] = box["shape_id"]
        objects.append(obj)
    raw = (json.dumps(document, ensure_ascii=False, allow_nan=False, indent=2) + "\n").encode("utf-8")
    digest = hashlib.sha256(raw).hexdigest()
    part = _embed(slide.part.package.presentation_part.presentation, raw, digest) if options.sidecar else None
    manifest = _manifest(document, options, planner, slide_index, objects, part)
    manifest["sidecar"]["document_sha256"] = digest
    manifest.pop("_document_bytes", None)
    return manifest


def add_to_slide(document, slide, frame, options=None):
    """Add one validated component to a slide. The caller owns a live Slide; a target is saved."""
    _require("textengine")
    document = te.Open(document)
    ident = document["id"]
    frame = te._validate_frame(frame, ident)
    options = te._validate_slide_export(options, ident)
    if isinstance(slide, te.SlideTargetParams):
        te._validate_slide_target(slide, ident)
        path = Path(slide.path)
        if not path.is_file():
            te._slide_fail("SLIDES_TARGET", ident, "path", "an existing .pptx file is required")
        from pptx import Presentation
        try:
            presentation = Presentation(str(path))
        except (OSError, ValueError, KeyError, zipfile.BadZipFile) as error:
            te._slide_fail("SLIDES_TARGET", ident, "path", "the file is not a readable PowerPoint deck")
            raise AssertionError("unreachable") from error
        if slide.index >= len(presentation.slides):
            te._slide_fail("SLIDES_TARGET", ident, "index", f"slide {slide.index} is outside this deck")
        manifest = _write(document, presentation.slides[slide.index], frame, options, slide.index)
        _atomic_replace(path, presentation.save)
        return manifest
    from pptx.slide import Slide
    if not isinstance(slide, Slide):
        te._slide_fail("SLIDES_TARGET", ident, "slide", "pass a python-pptx Slide or SlideTargetParams")
    return _write(document, slide, frame, options, _slide_index(slide, ident))


def export_pptx(document, path, frame=None, options=None):
    """Write a one-slide deck and the sibling slides manifest."""
    _require("textengine")
    document = te.Open(document)
    ident = document["id"]
    frame = default_frame() if frame is None else te._validate_frame(frame, ident)
    options = te._validate_slide_export(options, ident)
    from pptx import Presentation
    presentation = Presentation()
    presentation.slide_width = SLIDE_WIDTH
    presentation.slide_height = SLIDE_HEIGHT
    blank = next((layout for layout in presentation.slide_layouts if layout.name == "Blank"), None)
    if blank is None:
        te._slide_fail("SLIDES_UNSUPPORTED", ident, "layout", "the presentation template has no Blank layout")
    slide = presentation.slides.add_slide(blank)
    manifest = _write(document, slide, frame, options, 0)
    _atomic_replace(path, presentation.save)
    sidecar = Path(path).with_suffix(".slides.json")
    text = json.dumps(manifest, ensure_ascii=False, indent=2) + "\n"
    _atomic_replace(sidecar, lambda temporary: Path(temporary).write_text(text, encoding="utf-8"))
    return manifest


def _json_arg(text, ident, kind):
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        te._slide_fail("SLIDES_FRAME" if kind == "frame" else "SLIDES_UNSUPPORTED", ident, kind, "JSON is malformed")


def main(argv=None):
    parser = argparse.ArgumentParser(prog="python -m textengine.slides", description="TextEngine slide export. The executor is Python.")
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("add", "export"):
        sub = commands.add_parser(name)
        sub.add_argument("--component", required=True)
        sub.add_argument("--target", required=True)
        sub.add_argument("--index", default="0")
        sub.add_argument("--frame", default=None)
        sub.add_argument("--options", default=None)
    args = parser.parse_args(argv)
    try:
        document = te.Open(args.component)
        ident = document["id"]
        if args.frame:
            data = _json_arg(args.frame, ident, "frame")
            if not isinstance(data, dict) or set(data) != {"left", "top", "width", "height"}:
                te._slide_fail("SLIDES_FRAME", ident, "PptxFrameParams", "unknown or incomplete frame fields")
            frame = te.PptxFrameParams(left=data["left"], top=data["top"], width=data["width"], height=data["height"])
        elif args.command == "add":
            te._slide_fail("SLIDES_FRAME", ident, "PptxFrameParams", "add requires a frame")
        else:
            frame = None
        if args.options:
            data = _json_arg(args.options, ident, "SlideExportParams")
            allowed = {"fallback", "picture", "title", "caption", "alt_text", "values", "sidecar"}
            if not isinstance(data, dict) or set(data) - allowed:
                te._slide_fail("SLIDES_UNSUPPORTED", ident, "SlideExportParams", "unknown field")
            options = te.SlideExportParams(**data)
        else:
            options = te.SlideExportParams()
        if args.command == "add":
            if type(args.index) is not str or not args.index.isdigit():
                te._slide_fail("SLIDES_TARGET", ident, "index", "a zero-based integer is required")
            manifest = add_to_slide(document, te.SlideTargetParams(args.target, int(args.index)), frame, options)
        else:
            if args.index not in ("0", 0):
                te._slide_fail("SLIDES_TARGET", ident, "index", "a new deck has only slide 0")
            manifest = export_pptx(document, args.target, frame, options)
        json.dump(manifest, sys.stdout, ensure_ascii=False, allow_nan=False)
        sys.stdout.write("\n")
        return 0
    except (ValueError, TypeError, OSError) as error:
        sys.stderr.write(str(error) + "\n")
        return 2


if __name__ == "__main__":
    sys.exit(main())
