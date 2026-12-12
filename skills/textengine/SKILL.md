---
name: textengine
description: Discover, author, inspect, edit, style, save and embed exact scientific rich-text components with the installed TextEngine R/Python APIs or its optional bounded MCP tools.
---

# TextEngine

Use the installed package. Start with `Discover()` or MCP `discover_capabilities`;
inspect the one relevant signature with `get_parameters`. Read only the reference
needed below. Do not paste the complete README or rebuild unrelated content.

1. Construct with Text plus named content/Params constructors. Metric.value is an
   exact supplied string, including signed zero; units/uncertainty/source are supplied.
   Inline Paragraph content is a sequence: Python `Paragraph([Span("Text", bold=True)])`;
   R `Paragraph(list(Span("Text", bold=TRUE)))`. A single Span is not a sequence.
2. Inspect existing stable ids. Target Update preserves its target id. Replace,
   before, after, remove and move are supported; move specifies a different before id.
3. Style one node by replacing it with its current content plus StyleParams; configure
   the component separately with complete named Params. Preserve unrelated values.
4. Inspect the result, then Save/Open/Export through public operations. Do not infer
   that a retained value automatically changed an independently mounted browser.

## MCP

The host installs `textengine-py[agent]` and sets TEXTENGINE_WORKSPACE. Use get_example
for a short input. Constructor wire records are `{constructor, arguments}`; they call
existing named constructors. They are not saved as another document representation.

create_component constructs and Saves a new native file. inspect_component Opens
and inspects it; query finds nodes and target returns one exact native node.
update_component requires the last state_digest, applies public Update, and Saves
atomically. Reuse the returned state_digest for the next edit; inspect again only
when you need content readback or receive a stale refusal. save_component admits native browser
readback through Open/Save. export_component writes a fresh HTML file. Validation
and explanations never authorize writes. Only simple filenames are accepted.

Do not invent unsupported operations or estimate scientific fields. Unknown error
causes stay unknown. Use explain_error and the actual signature for recovery.

- [Authoring and targeted edits](references/authoring.md)
- [Scientific and formatting constraints](references/scientific.md)
- [Embedding, persistence and boundaries](references/integration.md)
