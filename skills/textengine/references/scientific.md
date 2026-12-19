# Scientific values and styling

Never infer uncertainty, units, bibliography or analytical results. Metric.value
must be supplied decimal text; "-0" and "9007199254740993.0001" remain strings.
Code and Equation typeset supplied content; neither executes analytical code.

```python
from textengine import Text, Paragraph, Span, Metric, StyleParams, TypographyParams, ThemeParams, Update
component = Text(Paragraph([Span("Supplied", bold=True), " result"], id="note"),
                 Metric(label="Value", value="-0", unit="m", uncertainty="owner supplied interval", id="value"))
component = Update(component, ThemeParams=ThemeParams(mode="ink"),
                   TypographyParams=TypographyParams(font_size=20))
component = Update(component, target="note", content=Paragraph("Supplied result",
                   StyleParams=StyleParams(color="#146C94", font_weight=700)))
```

R has equivalent named calls with TRUE/FALSE. Params records replace the named
configuration in full, so inspect current settings and supply all values you intend
to retain in that record. Do not pass anonymous native dictionaries as constructors.
For unsupported requests, preserve the package refusal; do not silently approximate.
