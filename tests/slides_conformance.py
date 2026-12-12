"""slides/1 conformance for TextEngine.

LibreOffice Impress is the target application exercised here. It is not
Microsoft PowerPoint. UNO edits are labelled as LibreOffice edits. A
python-pptx edit is labelled separately.
"""
from __future__ import annotations

import base64
import json
import os
import shutil
import socket
import subprocess
import sys
import textwrap
import time
import zipfile
from pathlib import Path

import pytest
from lxml import etree
from pptx import Presentation
from textengine import (
    AddToSlide,
    Export,
    Heading,
    Image,
    Link,
    List,
    Metric,
    Paragraph,
    PptxFrameParams,
    Rule,
    SlideExportParams,
    SlideTargetParams,
    Span,
    Text,
    TypographyParams,
    Break,
    Code,
    Disclosure,
    Equation,
    Footnote,
    Quote,
    Reference,
)

PNG = base64.b64decode("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8BQDwAEhQGAhKmMIQAAAABJRU5ErkJggg==")
NS = {"a": "http://schemas.openxmlformats.org/drawingml/2006/main", "p": "http://schemas.openxmlformats.org/presentationml/2006/main", "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships"}
EVIDENCE = Path(os.environ.get("SLIDES_EVIDENCE", "/tmp/textengine-slides-evidence.json"))


def document():
    uri = "data:image/png;base64," + base64.b64encode(PNG).decode()
    return Text(
        Heading("Observation", level=1, id="h"),
        Paragraph([Span("Alpha ", bold=True), Span("Beta", italic=True)], id="p"),
        Paragraph([Span("First"), Break(), Span("Second")], id="broken"),
        Paragraph([
            Span("b", bold=True), Span("i", italic=True), Span("u", underline=True),
            Span("s", strike=True), Span("c", code=True), Span("up", superscript=True),
            Span("down", subscript=True), Link("source", "https://example.org"),
        ], id="marks"),
        List([[Paragraph("one", id="b1")], [Paragraph("two", id="b2")]], id="bullets"),
        List([[Paragraph("A", id="n1")], [Paragraph("B", id="n2")]], ordered=True, type="A", start=3, id="numbers"),
        List([[Paragraph("outer", id="outer"), List([[Paragraph("inner", id="inner")]], id="nested")]], id="nest"),
        Metric("Supply", "1.0000000000000002", unit="m", uncertainty="0.01", source="owner", id="m"),
        Metric("Signed zero", "-0", id="z"),
        Equation(r"\frac{x}{y}", id="eq"),
        Code('x = "-0"\ny = "1.0000000000000002"', id="code"),
        Quote([Paragraph("quoted", id="quoted")], id="quote"),
        Disclosure("Methods", [Paragraph("opened", id="opened")], open=True, id="details"),
        Reference("[1]", "Source statement", "https://example.org", id="ref"),
        Footnote("1", "A note", id="note"),
        Rule(id="rule"),
        Image(uri, "dot", caption="cap", id="img"),
        id="doc", title="Observation note",
        TypographyParams=TypographyParams(font_size=14, line_height=1.2),
    )


def walk(shapes):
    for shape in shapes:
        if "GROUP" in str(shape.shape_type):
            yield from walk(shape.shapes)
        else:
            yield shape


def by_name(prs, name):
    found = [shape for shape in walk(prs.slides[0].shapes) if shape.name == name]
    assert len(found) == 1, name
    return found[0]


def test_core_import_does_not_load_pptx():
    proc = subprocess.run([sys.executable, "-c", "import sys,textengine; assert 'pptx' not in sys.modules"], capture_output=True, text=True)
    assert proc.returncode == 0, proc.stderr


def test_html_export_is_unchanged(tmp_path):
    path = tmp_path / "note.html"
    returned = Export(document(), path)
    assert returned == str(path)
    text = path.read_text(encoding="utf-8")
    assert "1.0000000000000002" in text and '"-0"' in text
    assert not (tmp_path / "note.slides.json").exists()
    with pytest.raises(ValueError, match="PptxFrameParams"):
        Export(document(), tmp_path / "again.html", PptxFrameParams=PptxFrameParams(0, 0, 1, 1))
    with pytest.raises(ValueError, match="AssetParams applies to HTML"):
        from textengine import AssetParams
        Export(document(), tmp_path / "deck.pptx", AssetParams=AssetParams())


def test_frame_and_option_validation():
    with pytest.raises(ValueError, match="SLIDES_FRAME"):
        PptxFrameParams(1.0, 0, 10, 10)
    with pytest.raises(ValueError, match="SLIDES_FRAME"):
        PptxFrameParams(True, 0, 10, 10)
    with pytest.raises(ValueError, match="SLIDES_FRAME"):
        PptxFrameParams(-1, 0, 10, 10)
    with pytest.raises(ValueError, match="SLIDES_FRAME"):
        PptxFrameParams(0, 0, 0, 10)
    with pytest.raises(TypeError):
        PptxFrameParams(left=0, top=0, width=10, height=10, extra=True)
    with pytest.raises(ValueError, match="SLIDES_UNSUPPORTED"):
        SlideExportParams(fallback="shrink")
    with pytest.raises(ValueError, match="SLIDES_UNSUPPORTED"):
        SlideExportParams(values="binary")
    with pytest.raises(ValueError, match="SLIDES_UNSUPPORTED"):
        SlideExportParams(title=1)
    with pytest.raises(ValueError, match="SLIDES_TARGET"):
        SlideTargetParams("deck.bin", 0)
    with pytest.raises(ValueError, match="SLIDES_TARGET"):
        SlideTargetParams("deck.pptx", -1)
    with pytest.raises(ValueError, match="SLIDES_TARGET"):
        SlideTargetParams("deck.pptx", True)


def test_missing_python_pptx_refuses(tmp_path):
    script = textwrap.dedent("""
        import builtins
        real = builtins.__import__
        def guarded(name, globals=None, locals=None, fromlist=(), level=0):
            if name == "pptx" or name.startswith("pptx."):
                raise ImportError("no pptx")
            return real(name, globals, locals, fromlist, level)
        builtins.__import__ = guarded
        from textengine import Export, Paragraph, Text
        try:
            Export(Text(Paragraph("x", id="p"), id="doc"), "out.pptx")
        except ValueError as error:
            assert str(error).startswith("SLIDES_UNAVAILABLE:"), error
            assert "textengine-py[slides]" in str(error)
        else:
            raise SystemExit("slide export succeeded without python-pptx")
        print("ok")
    """)
    proc = subprocess.run([sys.executable, "-c", script], cwd=tmp_path, capture_output=True, text=True)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert not (tmp_path / "out.pptx").exists()


def test_the_engine_commit_is_read_once(monkeypatch):
    import textengine.slides as slides

    slides._COMMIT_CACHE.clear()
    calls = {"n": 0}
    real = slides.subprocess.run

    def wrapped(args, **kwargs):
        if isinstance(args, (list, tuple)) and args and args[0] == "git":
            calls["n"] += 1
        return real(args, **kwargs)

    monkeypatch.setattr(slides.subprocess, "run", wrapped)
    monkeypatch.delenv("TEXTENGINE_COMMIT", raising=False)
    first = slides._commit()
    second = slides._commit()
    expected = real(["git", "-C", str(Path(slides.__file__).resolve().parents[2]), "rev-parse", "HEAD"], capture_output=True, text=True, timeout=2).stdout.strip()
    assert first == expected
    assert calls["n"] == 0
    assert first == second
    note = Text(Paragraph("One", id="p"), id="note", title="Note")
    other = Text(Paragraph("Two", id="q"), id="other", title="Other")
    presentation = Presentation()
    presentation.slide_width = 12192000
    presentation.slide_height = 6858000
    blank = presentation.slide_layouts[6]
    frame = slides.default_frame()
    left = AddToSlide(note, presentation.slides.add_slide(blank), PptxFrameParams=frame)
    right = AddToSlide(other, presentation.slides.add_slide(blank), PptxFrameParams=frame)
    assert calls["n"] == 0
    assert left["engine_commit"] == first
    assert right["engine_commit"] == first
    monkeypatch.setenv("TEXTENGINE_COMMIT", "0123456789abcdef0123456789abcdef01234567")
    assert slides._commit() == "0123456789abcdef0123456789abcdef01234567"
    assert calls["n"] == 0


def test_structure_metrics_bullets_and_sidecar(tmp_path):
    picture = tmp_path / "katex.png"
    picture.write_bytes(PNG)
    path = tmp_path / "note.pptx"
    manifest = Export(document(), path, SlideExportParams=SlideExportParams(picture=str(picture)))
    assert manifest["contract"] == "slides/1"
    assert manifest["engine"] == "TextEngine"
    assert manifest["executor"] == "python"
    assert manifest["component_id"] == "doc"
    assert manifest["values"] == "ignored"
    assert manifest["numeric"]["exact_values"] == 2
    assert manifest["numeric"]["signed_zero"] == 1
    assert manifest["numeric"]["missing"] == 0
    assert manifest["numeric"]["workbook_exact"] is None
    assert manifest["editability"] == "mixed"
    assert manifest["sidecar"]["part"] == "/customXml/item1.xml"
    assert (tmp_path / "note.slides.json").read_text(encoding="utf-8").strip()
    prs = Presentation(path)
    assert len(prs.slides) == 1
    assert prs.slide_width == 12192000 and prs.slide_height == 6858000
    shapes = list(walk(prs.slides[0].shapes))
    by_id = {}
    def collect(container):
        for shape in container:
            assert shape.shape_id not in by_id
            by_id[shape.shape_id] = shape.name
            if "GROUP" in str(shape.shape_type):
                collect(shape.shapes)
    collect(prs.slides[0].shapes)
    frame = manifest["frame"]
    for shape in shapes:
        assert int(shape.left) >= frame["left"]
        assert int(shape.top) >= frame["top"]
        assert int(shape.left) + int(shape.width) <= frame["left"] + frame["width"]
        assert int(shape.top) + int(shape.height) <= frame["top"] + frame["height"]
    for obj in manifest["objects"]:
        assert by_id[obj["shape_id"]] == obj["name"]
    paragraph = by_name(prs, "TextEngine:doc:paragraph:p")
    runs = paragraph.text_frame.paragraphs[0].runs
    assert [(run.text, run.font.bold, run.font.italic) for run in runs] == [("Alpha ", True, False), ("Beta", False, True)]
    metric = by_name(prs, "TextEngine:doc:metric:m")
    assert [run.text for run in metric.text_frame.paragraphs[0].runs][1] == "1.0000000000000002"
    zero = by_name(prs, "TextEngine:doc:metric:z")
    assert [run.text for run in zero.text_frame.paragraphs[0].runs][1] == "-0"
    bullet = etree.tostring(by_name(prs, "TextEngine:doc:paragraph:b1").text_frame.paragraphs[0]._p)
    assert b"buChar" in bullet and b'lvl="0"' in bullet
    first = etree.tostring(by_name(prs, "TextEngine:doc:paragraph:n1").text_frame.paragraphs[0]._p)
    second = etree.tostring(by_name(prs, "TextEngine:doc:paragraph:n2").text_frame.paragraphs[0]._p)
    assert b'alphaUcPeriod' in first and b'startAt="3"' in first
    assert b'startAt="4"' in second
    inner = etree.tostring(by_name(prs, "TextEngine:doc:paragraph:inner").text_frame.paragraphs[0]._p)
    assert b'lvl="1"' in inner and b"buChar" in inner
    marks = etree.tostring(by_name(prs, "TextEngine:doc:paragraph:marks")._element)
    assert b'strike="sngStrike"' in marks and b'baseline="30000"' in marks and b'baseline="-25000"' in marks and b'u="sng"' in marks
    assert b"hlinkClick" in marks
    broken = etree.tostring(by_name(prs, "TextEngine:doc:paragraph:broken")._element)
    assert b"<a:br" in broken or b":br" in broken
    body = etree.tostring(paragraph.text_frame._txBody.find("{http://schemas.openxmlformats.org/drawingml/2006/main}bodyPr"))
    assert b"noAutofit" in body and b'wrap="square"' in body and b"normAutofit" not in body
    code = by_name(prs, "TextEngine:doc:codeBlock:code")
    assert [p.text for p in code.text_frame.paragraphs] == ['x = "-0"', 'y = "1.0000000000000002"']
    names = [obj["name"] for obj in manifest["objects"]]
    assert names[-1] == "TextEngine:doc:footnote:note"
    assert "TextEngine:doc:blockMath:eq:katex" in names
    katex = next(obj for obj in manifest["objects"] if obj["name"].endswith(":katex"))
    assert katex["editability"] == "fallback-picture"
    image = next(obj for obj in manifest["objects"] if obj["name"] == "TextEngine:doc:image:img")
    assert image["editability"] == "native"
    package = zipfile.ZipFile(path)
    sidecar = package.read("customXml/item1.xml").decode()
    assert "1.0000000000000002" in sidecar and "-0" in sidecar
    assert "KaTeX rendering; OMML conversion" not in manifest["not_represented"]
    assert "blockquote left border" in manifest["not_represented"]
    assert "code highlighting colors" in manifest["not_represented"]
    assert "disclosure open state" in manifest["not_represented"]


def test_overflow_control_characters_and_network_images(tmp_path):
    path = tmp_path / "overflow.pptx"
    with pytest.raises(ValueError, match="SLIDES_TEXT_OVERFLOW: doc:") as caught:
        Export(document(), path, PptxFrameParams=PptxFrameParams(0, 0, 4000000, 20000))
    assert "doc" in str(caught.value)
    assert not path.exists()
    bad = Text(Paragraph("ok\x01", id="p"), id="doc")
    with pytest.raises(ValueError, match="SLIDES_TEXT_XML: doc:"):
        Export(bad, tmp_path / "xml.pptx")
    assert not (tmp_path / "xml.pptx").exists()
    remote = Text(Image("https://example.org/a.png", "remote", id="img"), id="doc")
    with pytest.raises(ValueError, match="SLIDES_PICTURE_REQUIRED: doc: image img"):
        Export(remote, tmp_path / "remote.pptx")
    with pytest.raises(ValueError, match="SLIDES_UNSUPPORTED: doc: image img"):
        Export(remote, tmp_path / "remote.pptx", SlideExportParams=SlideExportParams(fallback="refuse"))


def test_add_to_existing_slide_preserves_the_deck(tmp_path):
    from pptx import Presentation
    from pptx.util import Emu
    deck = tmp_path / "deck.pptx"
    prs = Presentation()
    prs.slide_width = 10000000
    prs.slide_height = 5000000
    slide = prs.slides.add_slide(prs.slide_layouts[6] if len(prs.slide_layouts) > 6 else prs.slide_layouts[0])
    kept = slide.shapes.add_textbox(Emu(1000), Emu(1000), Emu(100000), Emu(100000))
    kept.name = "preexisting"
    kept.text_frame.paragraphs[0].text = "keep"
    prs.save(deck)
    before = Presentation(deck)
    manifest = AddToSlide(Text(Paragraph([Span("Alpha ", bold=True), Span("Beta")], id="p"), id="doc"), SlideTargetParams(str(deck), 0), PptxFrameParams(200000, 200000, 3000000, 800000))
    after = Presentation(deck)
    assert len(after.slides) == 1
    assert after.slide_width == before.slide_width and after.slide_height == before.slide_height
    names = [shape.name for shape in walk(after.slides[0].shapes)]
    assert "preexisting" in names
    assert "TextEngine:doc:paragraph:p" in names
    assert manifest["slide_index"] == 0
    ids = [shape.shape_id for shape in after.slides[0].shapes]
    assert len(ids) == len(set(ids))
    with pytest.raises(ValueError, match="SLIDES_TARGET"):
        AddToSlide(Text(Paragraph("x", id="p"), id="doc"), SlideTargetParams(str(deck), 3), PptxFrameParams(0, 0, 100000, 100000))


def _soffice_executable():
    """The soffice on PATH. A full path avoids Windows CreateProcess preferring soffice.exe, whose --version does not return."""
    found = shutil.which("soffice")
    if not found:
        pytest.fail("LibreOffice soffice is not on PATH")
    return str(Path(found).resolve())


def _soffice(profile, outdir, source, target):
    profile.mkdir(parents=True, exist_ok=True)
    cmd = [_soffice_executable(), "--headless", "--norestore", "--nolockcheck", f"-env:UserInstallation={profile.as_uri()}", "--convert-to", target, "--outdir", str(outdir), str(source)]
    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    assert proc.returncode == 0, proc.stdout + proc.stderr


def _free_port():
    sock = socket.socket()
    sock.bind(("127.0.0.1", 0))
    port = sock.getsockname()[1]
    sock.close()
    return port


def _uno_interpreter():
    """The Python that can import uno. An explicit override wins; otherwise use LibreOffice's interpreter beside soffice."""
    override = os.environ.get("TEXTENGINE_UNO_PYTHON", "").strip()
    if override:
        chosen = Path(override)
        if not chosen.is_file():
            found = shutil.which(override)
            chosen = Path(found) if found else chosen
        if not chosen.is_file():
            pytest.fail(f"TEXTENGINE_UNO_PYTHON does not name an interpreter: {override}")
        candidates = [chosen]
        source = f"TEXTENGINE_UNO_PYTHON={override}"
    else:
        soffice = shutil.which("soffice")
        if not soffice:
            pytest.fail("LibreOffice soffice is not on PATH, so its bundled Python cannot be resolved")
        program = Path(soffice).resolve().parent
        names = ("python.exe", "python.bin", "python3", "python")
        candidates = [program / name for name in names if (program / name).is_file()]
        source = f"the LibreOffice program directory {program}"
        if not candidates:
            pytest.fail(
                "No LibreOffice Python was found next to soffice "
                f"({program}). Set TEXTENGINE_UNO_PYTHON to that interpreter."
            )
    detail = ""
    for candidate in candidates:
        try:
            probe = subprocess.run(
                [str(candidate), "-c", "import uno"],
                capture_output=True,
                text=True,
                timeout=30,
            )
        except (OSError, subprocess.TimeoutExpired) as exc:
            detail = f"{candidate}: {exc}"
            continue
        if probe.returncode == 0:
            return str(candidate)
        detail = f"{candidate}: {probe.stdout}{probe.stderr}".strip()
    pytest.fail(f"No UNO-capable Python interpreter was found via {source}. {detail}".strip())


def _uno_edit(path, name, old, new):
    interpreter = _uno_interpreter()
    port = _free_port()
    profile = path.parent / "uno-profile"
    if profile.exists():
        shutil.rmtree(profile)
    profile.mkdir()
    proc = subprocess.Popen(
        [_soffice_executable(), "--headless", "--norestore", "--nolockcheck", "--nologo", "--nodefault", f"-env:UserInstallation={profile.as_uri()}", f"--accept=socket,host=127.0.0.1,port={port};urp;StarOffice.ServiceManager"],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True,
    )
    script = textwrap.dedent(f"""
        import os, time, uno
        from com.sun.star.beans import PropertyValue
        from com.sun.star.connection import NoConnectException
        port = {port}
        path = {str(path)!r}
        name = {name!r}
        old = {old!r}
        new = {new!r}
        local = uno.getComponentContext()
        resolver = local.ServiceManager.createInstanceWithContext("com.sun.star.bridge.UnoUrlResolver", local)
        ctx = None
        for _ in range(40):
            try:
                ctx = resolver.resolve(f"uno:socket,host=127.0.0.1,port={{port}};urp;StarOffice.ComponentContext")
                break
            except Exception:
                time.sleep(0.25)
        if ctx is None:
            raise SystemExit("UNO did not accept a connection")
        desktop = ctx.ServiceManager.createInstanceWithContext("com.sun.star.frame.Desktop", ctx)
        prop = PropertyValue(); prop.Name = "Hidden"; prop.Value = True
        doc = desktop.loadComponentFromURL(uno.systemPathToFileUrl(os.path.abspath(path)), "_blank", 0, (prop,))
        def find(container):
            count = container.getCount()
            for index in range(count):
                shape = container.getByIndex(index)
                try:
                    if shape.getName() == name:
                        return shape
                except Exception:
                    pass
                try:
                    found = find(shape)
                except Exception:
                    found = None
                if found is not None:
                    return found
            return None
        shape = find(doc.getDrawPages().getByIndex(0))
        if shape is None:
            raise SystemExit("shape not found")
        text = shape.getText()
        whole = text.getString()
        index = whole.find(old)
        if index < 0:
            raise SystemExit("portion not found: " + whole)
        cursor = text.createTextCursor()
        cursor.gotoStart(False)
        cursor.goRight(index, False)
        cursor.goRight(len(old), True)
        if cursor.getString() != old:
            raise SystemExit("selected " + cursor.getString())
        cursor.setString(new)
        doc.store()
        doc.close(True)
        print("edited")
    """)
    try:
        editor = subprocess.run([interpreter, "-c", script], capture_output=True, text=True, timeout=60)
        assert editor.returncode == 0, editor.stdout + editor.stderr
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=10)
        except subprocess.TimeoutExpired:
            proc.kill()


def test_libreoffice_round_trip_and_text_edits(tmp_path):
    if not shutil.which("soffice") or not shutil.which("pdftoppm"):
        pytest.fail("LibreOffice and pdftoppm are required for slide conformance")
    picture = tmp_path / "katex.png"
    picture.write_bytes(PNG)
    source = tmp_path / "note.pptx"
    manifest = Export(document(), source, SlideExportParams=SlideExportParams(picture=str(picture)))
    edited = tmp_path / "edited.pptx"
    shutil.copy(source, edited)
    prs = Presentation(edited)
    run = by_name(prs, "TextEngine:doc:paragraph:p").text_frame.paragraphs[0].runs[1]
    assert run.text == "Beta"
    run.text = "Beta-pptx"
    prs.save(edited)
    lo_edit = tmp_path / "lo-edit"
    _soffice(tmp_path / "profile-edit", lo_edit, edited, "pptx")
    reopened = Presentation(lo_edit / "edited.pptx")
    after = by_name(reopened, "TextEngine:doc:paragraph:p").text_frame.paragraphs[0].text
    assert "Beta-pptx" in after
    uno_path = tmp_path / "uno.pptx"
    shutil.copy(source, uno_path)
    _uno_edit(uno_path, "TextEngine:doc:paragraph:p", "Beta", "Beta-uno")
    uno_prs = Presentation(uno_path)
    uno_runs = [run.text for run in by_name(uno_prs, "TextEngine:doc:paragraph:p").text_frame.paragraphs[0].runs]
    assert "Beta-uno" in "".join(uno_runs)
    round_dir = tmp_path / "lo-round"
    _soffice(tmp_path / "profile-round", round_dir, source, "pptx")
    rounded = Presentation(round_dir / "note.pptx")
    round_names = [shape.name for shape in walk(rounded.slides[0].shapes)]
    for obj in manifest["objects"]:
        if obj["kind"] == "group":
            assert any(shape.name == obj["name"] for shape in rounded.slides[0].shapes)
        else:
            assert obj["name"] in round_names
    round_xml = etree.tostring(rounded.slides[0]._element)
    assert b"buChar" in round_xml and b"buAutoNum" in round_xml
    assert b"1.0000000000000002" in round_xml and b"-0" in round_xml
    our_ids = {obj["name"]: obj["shape_id"] for obj in manifest["objects"]}
    lo_ids = {}
    def collect(container):
        for shape in container:
            lo_ids[shape.name] = shape.shape_id
            if "GROUP" in str(shape.shape_type):
                collect(shape.shapes)
    collect(rounded.slides[0].shapes)
    custom_after = [name for name in zipfile.ZipFile(round_dir / "note.pptx").namelist() if name.startswith("customXml/")]
    pdf_dir = tmp_path / "pdf"
    pdf_dir.mkdir()
    _soffice(tmp_path / "profile-pdf", pdf_dir, source, "pdf")
    subprocess.run(["pdftoppm", "-png", str(pdf_dir / "note.pdf"), str(pdf_dir / "page")], check=True)
    pages = list(pdf_dir.glob("page*.png"))
    assert pages and pages[0].stat().st_size > 1000
    version = subprocess.run([_soffice_executable(), "--version"], capture_output=True, text=True, timeout=60).stdout.strip()
    evidence = {
        "manifest": manifest,
        "libreoffice": {
            "version": version,
            "is_microsoft_powerpoint": False,
            "round_trip": {
                "names_preserved": True,
                "bullets_preserved": True,
                "exact_metric_text_preserved": True,
                "signed_zero_text_preserved": True,
                "shape_ids_reassigned": our_ids != {name: lo_ids.get(name) for name in our_ids},
                "custom_xml_parts_after_resave": custom_after,
            },
            "pdf_pages": len(pages),
        },
        "edits": {
            "text_engine_objects_only": "TextEngine has no chart, table, or diagram object. The editability proof is the two-run paragraph.",
            "python_pptx": {"shape": "TextEngine:doc:paragraph:p", "run_index": 1, "before": "Beta", "after": "Beta-pptx", "after_libreoffice_resave": after, "counts_as_target_application_edit": False},
            "libreoffice_uno": {"shape": "TextEngine:doc:paragraph:p", "before": "Beta", "after": "Beta-uno", "runs": uno_runs, "counts_as_target_application_edit": True},
        },
    }
    EVIDENCE.write_text(json.dumps(evidence, indent=2) + "\n", encoding="utf-8")
    (tmp_path / "evidence.json").write_text(EVIDENCE.read_text(encoding="utf-8"), encoding="utf-8")


def test_r_witness_matches_python_inventory(tmp_path):
    if not shutil.which("Rscript"):
        pytest.fail("Rscript is required for the R slide witness")
    component = tmp_path / "component.json"
    from textengine import Save
    Save(document(), component)
    picture = tmp_path / "katex.png"
    picture.write_bytes(PNG)
    options = SlideExportParams(picture=str(picture))
    python_manifest = Export(document(), tmp_path / "python.pptx", SlideExportParams=options)
    out = tmp_path / "r-out"
    out.mkdir()
    proc = subprocess.run(["Rscript", str(Path(__file__).with_name("r_slides.R")), str(out), str(component), str(picture)], capture_output=True, text=True, timeout=120)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    r_manifest = json.loads((out / "r-manifest.json").read_text(encoding="utf-8"))
    assert r_manifest["executor"] == "python"
    assert r_manifest["engine"] == "TextEngine"

    def inventory(manifest):
        return [(obj["name"], obj["kind"], obj["editability"], obj.get("text"), obj.get("value"), obj.get("fallback_reason")) for obj in manifest["objects"]]

    assert inventory(r_manifest) == inventory(python_manifest)
    assert r_manifest["numeric"] == python_manifest["numeric"]
    assert r_manifest["not_represented"] == python_manifest["not_represented"]
    assert "R slides witness" in proc.stdout
