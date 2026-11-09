"""Frozen authoring trial implemented exclusively through real MCP tools."""
import asyncio
from pathlib import Path
import sys
from protocol import Protocol


def record(constructor, **arguments):
    return {"constructor": constructor, "arguments": arguments}


async def main(out):
    out = Path(out).resolve()
    if not out.is_dir() or any(out.iterdir()):
        raise ValueError("argv[1] must be an already-created empty output directory")
    async with Protocol(out) as c:
        await c.client.list_tools()
        state = await c.call("create_component", filename="component.json", spec=record(
            "Text", id="trial", title="Laboratory note", content=[
                record("Heading", content="Supplied study", id="heading"),
                record("Paragraph", content="Initial note", id="note"),
                record("Paragraph", content="Keep this exact.", id="keep"),
                record("Metric", label="Signal", value="9007199254740993.0000000000000001", unit="mV", uncertainty="owner supplied +/-0.2", source="Lab A r7", id="signal"),
                record("Metric", label="Zero", value="-0", id="zero"),
                record("Equation", latex="x^2", id="math"),
                record("Code", text="raise RuntimeError('not executed')", language="python", id="code"),
            ]))
        state = await c.call("inspect_component", filename="component.json", target="note")

        async def update(**arguments):
            nonlocal state
            state = await c.call("update_component", filename="component.json", expected_digest=state["state_digest"], **arguments)
            return state

        await update(target="note", content=record("Paragraph", content="Verified explanation"))
        await update(target="note", action="after", content=record("Paragraph", content="Temporary", id="temporary"))
        await update(target="temporary", action="remove")
        await update(target="keep", action="move", before="note")
        await update(configuration=[record("ThemeParams", mode="ink"), record("TypographyParams", font_size=21, line_height=1.6)])
        await update(target="note", content=record("Paragraph", content=[record("Span", text="Verified explanation", bold=True)], StyleParams=record("StyleParams", color="#146C94", font_weight=700)))
        await update(target="signal", content=record("Metric", label="Signal", value="9007199254740993.0000000000000002", unit="mV", uncertainty="owner supplied +/-0.2", source="Lab A r7"))

        refusals = []
        try:
            await update(target="note", action="estimate")
        except ValueError as exc:
            refusals.append({"action": "estimate", "error": str(exc)})
        else:
            raise AssertionError("Unsupported action unexpectedly accepted")
        state = await c.call("inspect_component", filename="component.json", target="note")
        await update(target="note", content=record("Paragraph", content=[record("Span", text="Verified explanation", bold=True)], StyleParams=record("StyleParams", color="#146C94", font_weight=700)))
        try:
            await update(configuration=[record("StyleParams", color="red")])
        except ValueError as exc:
            refusals.append({"StyleParams.color": "red", "error": str(exc)})
        else:
            raise AssertionError("Invalid color unexpectedly accepted")
        state = await c.call("inspect_component", filename="component.json")
        await update(configuration=[record("ThemeParams", mode="ink"), record("TypographyParams", font_size=21, line_height=1.6)])
        # Every inspect/export reopens the retained native file through public MCP.
        state = await c.call("inspect_component", filename="component.json", target="signal")
        await c.call("export_component", filename="component.json", output="component.html", expected_digest=state["state_digest"], mode="standalone")
        await c.call("export_component", filename="component.json", output="assets.html", expected_digest=state["state_digest"], mode="assets")
        await c.call("export_component", filename="component.json", output="trial-fragment.html", expected_digest=state["state_digest"], mode="fragment", include_assets=False)
        companion = await c.call("create_component", filename="companion.json", spec=record("Text", id="companion", content=[record("Paragraph", content="Other component", id="note")]))
        await c.call("export_component", filename="companion.json", output="companion-fragment.html", expected_digest=companion["state_digest"], mode="fragment", include_assets=False)
        # Only generated, trusted HTML assets/fragments are read by the host.
        (out / "embed.html").write_text("<!doctype html><html><head><meta charset=\"utf-8\">" + (out / "assets.html").read_text(encoding="utf8") + "</head><body>" + (out / "trial-fragment.html").read_text(encoding="utf8") + (out / "companion-fragment.html").read_text(encoding="utf8") + "</body></html>", encoding="utf8")
        import json
        (out / "refusals.json").write_text(json.dumps(refusals, indent=2), encoding="utf8")


if __name__ == "__main__":
    asyncio.run(main(sys.argv[1]))
