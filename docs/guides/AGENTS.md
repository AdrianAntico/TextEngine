# Agent-native TextEngine

TextEngine follows the reference pattern of capability cards, exact public signature
inspection, short skills, bounded native execution and actionable refusals. The agent
adapter has no renderer, analytical engine, document registry or persistence format.

## Public access and examples

`textengine.agent.capabilities(task, limit)` finds maintained workflows.
`parameters(operation)` projects the actual installed Python signature and help;
R agents use Discover() and ?Operation. `example(id)` returns one concise public
constructor/edit specimen. `construct(spec)` resolves a bounded constructor call
through public APIs. [Generated reference](../api/AGENT-API.md).

Use [the task skill](../../skills/textengine/SKILL.md) for concise workflows. The
existing [R/Python API](../api/API.md) and [host contract](INTEGRATION.md) remain
canonical. CONTRIBUTING.md is contributor guidance and is not required runtime input.

## Optional MCP setup

```text
python -m pip install 'textengine-py[agent]'
```

Configure TEXTENGINE_WORKSPACE to one existing authorized directory and run
`python -m textengine.mcp_server` or `textengine-mcp` over stdio. The MCP extra
pins the same mcp==2.3.0 SDK used by TableEngine; importing TextEngine needs none
of it. There is no hosted endpoint or arbitrary filesystem/code execution tool.

| Tool | Existing public behavior |
| --- | --- |
| discover_capabilities | Maintained task cards and public operation names |
| get_parameters | Actual installed signature, defaults and help |
| get_example | One short data-only constructor or workflow example |
| create_component | Public content/Params constructors, then native Save |
| inspect_component | Open + Inspect; query or exact stable target; bounded summaries |
| update_component | Public targeted Update, then guarded atomic Save |
| validate_component | Public constructors + Inspect, no file write |
| save_component | Open/Save of native version-3 host/browser readback |
| export_component | Native Export, Render fragment, or shared Assets to fresh HTML files. PowerPoint stays on AddToSlide and Export(format="pptx"); it is not an MCP workspace write |
| explain_error | Known recovery guidance; unknown causes remain unknown |

create/update inputs use `{constructor, arguments}` records. Names are allowlisted,
arguments bind to current signatures, nested Params use their public constructors,
and the native validator remains authoritative. They are transient calls, never a
second saved representation. get_parameters exposes every named argument.

Updates require the current native-file state_digest. Reinspect after a stale
refusal. Atomic writes and short exclusive file locks protect cooperating tools;
external host writers must coordinate. This guard is not a native editor revision.
Only simple json/html filenames in the configured workspace are accepted. No
traversal, links, device names, unrestricted reads or code evaluation are exposed.
Agent inputs/files are bounded to 2 MB, constructor calls to 1000 records/depth 30,
and inspection returns 20 node summaries by default, up to 100 when requested.
Exact native nodes are returned for an explicitly requested target. Set
`include_document=True` on inspect_component to request the complete validated
native component for Save-as or host exchange; pass it unchanged to save_component.
Default inspection stays compact. Unresolved citations refuse before any write.

## R and live browser boundaries

MCP executes Python only. It does not pretend to dispatch R, attach to arbitrary
browser tabs, capture current DOM selection, or manufacture paint acknowledgments.
R public constructors and Save/Open use the same native component and have focused
installed execution and cross-language checks. Native mounted handles, events and
revisions remain owned by the existing host integration. Downstream products can
Save validated readback, inspect, update and export these components without any
ReportIntelligence-specific behavior here.

## Verification and effectiveness

The maintained [benchmark](../../dev/validation/agent-effectiveness/README.md) freezes
identical tasks and objective artifact checks across API-only, README, skill, MCP,
and skill+MCP conditions. Deterministic tests verify the adapter and real protocol;
independent agent runs are reported separately, including unsuccessful outcomes,
invalid requests, measured calls and unavailable token metrics.
