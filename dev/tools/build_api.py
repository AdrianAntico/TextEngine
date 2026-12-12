"""Generate current public signatures from an installed package."""
from pathlib import Path
import inspect
import textengine
root=Path(__file__).resolve().parents[2]
lines=["# Public component API","","Generated from the installed Python package. R exposes matching named operations; use Discover() and explicit R help.",""]
for name in textengine.__all__:
    fn=getattr(textengine,name)
    lines+=["## "+name,"","~~~python",name+str(inspect.signature(fn)),"~~~","",inspect.getdoc(fn) or "Typed component configuration.",""]
lines+=["## Configuration semantics","","TypographyParams configures the reading surface. StyleParams configures that surface or one node/span. Nullable typography inherits. FontAxisParams takes typed axis objects; fonts remain host-owned.","","Update without a target replaces the complete supplied Params record. Do not mix node actions and whole-component configuration. The browser takes the same validated record shape through its independent handle.","","See README for examples, limitations, and host integration."]
(root/"docs/api/API.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
