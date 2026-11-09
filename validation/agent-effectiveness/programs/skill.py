"""Bounded TextEngine public-API authoring trial."""
import json
import sys
from pathlib import Path
import textengine as te


def main():
    output = Path(sys.argv[1]).resolve()
    output.mkdir(parents=True, exist_ok=True)
    te.Discover()
    component = te.Text(
        te.Heading("Supplied study", id="heading"),
        te.Paragraph("Initial note", id="note"),
        te.Paragraph("Keep this exact.", id="keep"),
        te.Metric(label="Signal", value="9007199254740993.0000000000000001",
                  unit="mV", uncertainty="owner supplied +/-0.2", source="Lab A r7", id="signal"),
        te.Metric(label="Zero", value="-0", id="zero"),
        te.Equation(latex="x^2", id="math"),
        te.Code(text="raise RuntimeError('not executed')", language="python", id="code"),
        id="trial", title="Laboratory note")

    inspected = te.Inspect(component)
    assert next(n for n in inspected["nodes"] if n["id"] == "note")["type"] == "paragraph"
    component = te.Update(component, target="note", content=te.Paragraph("Verified explanation"))
    component = te.Update(component, target="note", content=te.Paragraph("Temporary", id="temporary"), action="after")
    component = te.Update(component, target="temporary", action="remove")
    component = te.Update(component, target="keep", action="move", before="note")

    refusals = []
    for name, operation in [
        ("unsupported estimate", lambda: te.Update(component, target="signal", action="estimate")),
        ("invalid component color", lambda: te.Update(component, StyleParams=te.StyleParams(color="red"))),
    ]:
        before = te.Inspect(component)
        try:
            operation()
        except Exception as error:
            refusals.append({"request": name, "error_type": type(error).__name__, "message": str(error)})
        else:
            raise AssertionError("Required refusal did not occur: " + name)
        assert te.Inspect(component) == before

    state = te.Inspect(component)["document"]
    typography = dict(state["typography"])
    typography.update(font_size=21, line_height=1.6)
    typography["FontAxisParams"] = tuple(te.FontAxisParams(**axis) for axis in typography["FontAxisParams"])
    theme = dict(state["theme"])
    theme["mode"] = "ink"
    component = te.Update(component,
                          ThemeParams=te.ThemeParams(**theme),
                          TypographyParams=te.TypographyParams(**typography),
                          StyleParams=te.StyleParams(**state["style"]))
    note = next(n for n in te.Inspect(component)["document"]["content"]["content"] if n.get("attrs", {}).get("id") == "note")
    note_text = "".join(n["text"] for n in note["content"])
    component = te.Update(component, target="note",
                          content=te.Paragraph([te.Span(note_text, bold=True)],
                                               StyleParams=te.StyleParams(color="#146C94", font_weight=700)))
    signal = next(n for n in te.Inspect(component)["document"]["content"]["content"] if n.get("attrs", {}).get("id") == "signal")
    attrs = signal["attrs"]
    component = te.Update(component, target="signal", content=te.Metric(
        label=attrs["label"], value="9007199254740993.0000000000000002",
        unit=attrs["unit"], uncertainty=attrs["uncertainty"], source=attrs["source"],
        id=attrs["id"], StyleParams=te.StyleParams(**attrs["style"])))
    te.Inspect(component)
    te.Save(component, str(output / "component.json"))
    reopened = te.Open(str(output / "component.json"))
    assert te.Inspect(reopened) == te.Inspect(component)
    te.Export(reopened, str(output / "component.html"))
    companion = te.Text(te.Paragraph("Other component", id="note"), id="companion")
    assets = te.Assets()
    first = te.Render(reopened, assets=False)
    second = te.Render(companion, assets=False)
    (output / "embed.html").write_text(
        '<!doctype html><html><head><meta charset="utf-8"><title>Laboratory components</title>'
        + str(assets) + '</head><body>' + str(first) + str(second) + '</body></html>', encoding="utf-8")
    (output / "refusals.json").write_text(json.dumps(refusals, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
