# Author and edit

```python
from textengine import Text, Heading, Paragraph, Metric, Update, Inspect, Save, Open
component = Text(Heading("Study", id="title"), Paragraph("Initial note", id="note"),
                 Metric(label="Reading", value="1.0000000000000002", unit="m", id="reading"), id="study")
component = Update(component, target="note", content=Paragraph("Edited explanation"))
print(Inspect(component)["nodes"])
Save(component, "study.json")
restored = Open("study.json")
```

```r
library(TextEngine)
component <- Text(Heading("Study", id="title"), Paragraph("Initial note", id="note"),
                  Metric(label="Reading", value="1.0000000000000002", unit="m", id="reading"), id="study")
component <- Update(component, target="note", content=Paragraph("Edited explanation"))
Inspect(component)$nodes
Save(component, "study.json")
restored <- Open("study.json")
```

For insertion, supply a typed node and action="before" or "after". For removal,
pass the target and action="remove". To move an existing node, pass action="move"
and before="another-existing-id". Invalid structure or references refuse without
changing the original. A replacement inherits the target identity automatically.
MCP uses the same constructor names/arguments in data-only records and stores the
same native component. Inspect stable ids rather than guessing generated names.
