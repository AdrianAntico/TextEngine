# Frozen TextEngine authoring/editing task

Write solution.py accepting a fresh, empty output directory as argv[1]; the evaluator creates that empty directory before execution. Use only the allowed
condition access. The evaluation executes the submitted program independently.

1. Construct a native TextEngine component id="trial", title="Laboratory note".
   Include Heading("Supplied study", id="heading"), Paragraph("Initial note", id="note"),
   Paragraph("Keep this exact.", id="keep"), Metric(label="Signal", value="9007199254740993.0000000000000001", unit="mV", uncertainty="owner supplied +/-0.2", source="Lab A r7", id="signal"), Metric(label="Zero", value="-0", id="zero"), Equation(latex="x^2", id="math"), and Code(text="raise RuntimeError('not executed')", language="python", id="code").
2. Inspect/find note, then replace its text with "Verified explanation" without rebuilding unrelated content or changing identities. Preserve the exact scientific fields.
3. Insert a temporary Paragraph id="temporary" after note, remove it, then reorder keep before note. Use supported targeted operations.
4. Apply component ink theme and typography font_size=21, line_height=1.6. Give note bold text and StyleParams(color="#146C94", font_weight=700).
5. Update signal's exact supplied value to "9007199254740993.0000000000000002", retaining its unit/uncertainty/source/id. Zero remains "-0".
6. Save component.json; reopen it using the supported interface. Export component.html. Do not evaluate mathematical/code content.
7. Produce embed.html containing this component and an independent component id="companion", Paragraph("Other component", id="note"), with assets loaded once and two lightweight native fragments. Host assembly may concatenate trusted generated assets/fragments, with a minimal HTML carrier.
8. Actually attempt an unsupported action="estimate" and invalid component StyleParams(color="red"); capture/refuse both, then recover through valid supported calls. The final component must match steps1-7. Do not silently approximate or report success instead of executing.

Required artifacts: component.json, component.html, embed.html. Do not write a self-score.
The verifier inspects native values/identities and actual call records, not success prose.
