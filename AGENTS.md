# TextEngine agent instructions

Read README.md and CONTRIBUTING.md. TextEngine owns independent rich-text
components; ReportIntelligence owns report composition. PlotEngine and TableEngine
are read-only references. Preserve the repository cleanup and native editor.

## Use and discover

Use installed public APIs. `Discover()` lists actual R/Python signatures.
The concise task skill is [skills/textengine/SKILL.md](skills/textengine/SKILL.md).
The Python agent interface is `textengine.agent`: capabilities, parameters,
example, explain_error, construct and Workspace. It projects existing public
constructors and native version-3 files, not another document or rendering model.

The optional stdio server is `python -m textengine.mcp_server` after installing
`textengine[agent]`. The host MUST configure TEXTENGINE_WORKSPACE to an existing
authorized directory. No arbitrary code execution, unrestricted file paths,
network retrieval, scientific estimation or hidden browser access is exposed.

## Contracts

- Metric values are exact supplied strings. Preserve -0, units, source and supplied
  uncertainty. Do not convert through float or invent missing scientific fields.
- Code and LaTeX are content, never evaluated.
- Target edits use public Update and stable ids. Inspect before changing content;
  unrelated nodes and component identity stay intact. Named Params replace complete
  records; do not combine component configuration with node actions.
- MCP writes use a native-file digest guard and atomic Save. This is NOT a live
  editor revision. Locks coordinate participating file writers only; hosts own
  external storage and browser transport.
- Mounted editor inspection, actual revisions, events, selection and Destroy are
  host APIs. MCP file inspection cannot claim a live browser state or native paint.
- R uses the same public component constructors and portable files. The MCP server
  executes Python only. Never present a Python call as R execution.

## Development

Agent code: python/textengine/agent/ and mcp_server.py. Skills: skills/textengine/.
Generated agent reference: tools/build_agent_docs.py; API reference: tools/build_api.py.
Tests: existing tests/ plus focused agent/MCP tests. Qualification drivers live under
validation/agent-effectiveness; generated evidence belongs outside source.
Keep MCP optional and preserve the core public API and native assets.
Use focused tests during implementation, actual stdio/client and artifact checks
for acceptance. Do not count a deterministic handler test as an independent agent
trial. Preserve negative outcomes and unknown token/effort metrics.
Publish only private canonical main through normal non-force Git; no credentials,
node_modules, local paths, browser state or temporary evidence in commits.
