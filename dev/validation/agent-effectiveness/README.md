# Frozen agent-effectiveness comparison

TASK.md is identical across five conditions: API alone, README/docs, skill, MCP,
and skill+MCP. Use fresh independent agent contexts with the same available model,
no access to other solutions or evaluator answers. Agents submit executable programs;
replay.py runs them in new directories and independently checks native artifacts.
protocol.py records real stdio requests, errors and bytes. No product behavior is
hardcoded for these tasks. Core scientific/native fixtures are supplied, not estimated.

Run with the installed candidate on PYTHONPATH:

```text
python dev/validation/agent-effectiveness/replay.py SOLUTION.py NEW_OUTPUT
```

The observer wraps public functions only in the benchmark process; it does not
change installed product code or results. API-call counts include public entry
calls; protocol counts are not directly equivalent work units. Execution times
include observer/file/protocol overhead, exclude model authoring time, and are not
product-performance or productivity benchmarks. Tokens and orchestration tool calls
remain unknown unless directly supplied by the host. Explicit refusals are separate
from unintended failures; artifacts, not agent success claims, determine completion.
Use fresh workspace/task copies for independent reruns. Do not rerun the agent
campaign merely because an unchanged deterministic test or documentation check runs.

## Preserved independent runs

`programs/` contains the five independently authored submissions. `RESULTS.json`
contains objective replay receipts. See [qualification](../../../docs/qualification/AGENT-NATIVE.md)
for measured boundaries and first failures. To replay a submission, add this
benchmark directory to PYTHONPATH as well as the installed package; MCP conditions
also require the optional agent dependencies. Supply a new output directory.
`browser.py BASE_URL EVIDENCE_DIRECTORY` runs focused Playwright CLI checks of the
five replay outputs (set TEXTENGINE_PWCLI and optionally TEXTENGINE_NODE). Serve
only the local replay evidence directory; the driver uses the condition paths
recorded in the receipts. Browser output is native installed rendering, not a
separate demonstration renderer.
