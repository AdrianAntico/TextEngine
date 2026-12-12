# Final-closure reproducers

TASK.md freezes the supplied complex-document task. api.py and combined.py are
independent agent submissions (only trailing whitespace normalized). replay.py
observes actual public calls and checks native artifacts, exact unrelated nodes,
formatting, scientific values, intermediate insert/move, refusal and export.

Use the installed candidate first on PYTHONPATH. Add ../agent-effectiveness to
PYTHONPATH for the real stdio Protocol helper; MCP also needs the optional agent
dependencies. Every replay output directory must be new:

```text
python dev/validation/final-closure/replay.py dev/validation/final-closure/api.py NEW_OUTPUT
python dev/validation/final-closure/replay.py dev/validation/final-closure/combined.py NEW_OUTPUT
python dev/validation/final-closure/performance.py EXISTING_OUTPUT
Rscript dev/validation/final-closure/performance.R EXISTING_OUTPUT
```

Browser verification reuses dev/tools/component_acceptance.py with installed exports
from dev/examples/components.py, dev/examples/components.R and dev/examples/integration.py.
Use --table on the latter only with an already qualified installed TableEngine.
No other package is installed or changed by that example. Evidence stays outside
source. See [qualification](../../../docs/qualification/QUALIFICATION.md).
