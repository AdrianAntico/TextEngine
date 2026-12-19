"""Six independent text components; supplied NOAA values, no estimation."""
from textengine import *
from pathlib import Path
SOURCE="https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_annmean_gl.txt"
def components():
    return {
      "editorial":Text(
        Paragraph("FIELD NOTE / 2024",StyleParams=StyleParams(color="#087e8b",font_size=12,letter_spacing=2)),
        Heading("The atmosphere,\none observation at a time.",level=1,id="headline"),
        Paragraph([Span("422.79",bold=True),Span(" ppm is the supplied 2024 global annual mean. A number becomes useful when its units, provenance and uncertainty travel with it.")]),
        Paragraph([Span("Read the supplied record ",italic=True),Citation(target="source",label="1")]),
        Reference(label="1 / NOAA GML",content="Annual global CO2 record; file revision 9 October 2026.",href=SOURCE,id="source"),
        title="Editorial typography",id="editorial",TypographyParams=TypographyParams(font_size=21,line_height=1.7),
        StyleParams=StyleParams(padding=32,border_width=1,border_color="#dce5e9",radius=12)),
      "equation":Text(
        Paragraph("READ THE RELATION",StyleParams=StyleParams(color="#087e8b",font_size=12,letter_spacing=2)),
        Heading("Concentration is a ratio.",level=1),
        Equation(r"x_{\mathrm{CO_2}}=\frac{n_{\mathrm{CO_2}}}{n_{\mathrm{dry\ air}}}",id="relation"),
        Paragraph([Span("One ppm denotes one micromole per mole. "),Equation(r"10^{-6}",inline=True),Span(" is a scale, not an uncertainty estimate.")]),
        Disclosure(summary="What this equation does and does not say",content=[Paragraph("The expression defines dry-air mole fraction. TextEngine typesets the supplied expression; it does not calculate atmospheric concentration or establish a confidence interval.")],id="explanation"),
        title="Scientific explanation",id="equation",EditorParams=EditorParams(editable=True,toolbar=True,inspector=True),StyleParams=StyleParams(padding=28)),
      "dynamic":Text(Paragraph("GLOBAL ANNUAL MEAN",StyleParams=StyleParams(font_size=12,letter_spacing=2)),
        Metric(label="2023 / NOAA GML",value="419.35",unit="ppm",uncertainty="Supplied uncertainty: 0.10 ppm; not labelled a confidence interval.",source=SOURCE,id="observation"),
        Paragraph("A host can replace this observation with the supplied 2024 record using Update. No values are inferred.",id="explain"),
        title="Exact dynamic analytical text",id="dynamic",ThemeParams=ThemeParams(mode="ink"),StyleParams=StyleParams(padding=28,radius=12)),
      "editable":Text(Heading("Your words, precisely.",level=1,id="edit-title"),
        Paragraph([Span("Select these words",bold=True),Span(" and change their emphasis. The native editor owns selection, history and clipboard behavior.")],id="edit"),
        Paragraph([Span("CO"),Span("2",subscript=True),Span(" / m"),Span("3",superscript=True),Span(" / \u0394 / \u00b1 / \u0627\u0644\u0639\u0631\u0628\u064a\u0629 / \u65e5\u672c\u8a9e")],id="unicode"),
        title="Directly editable rich text",id="editable",EditorParams=EditorParams(editable=True,toolbar=True,inspector=True),StyleParams=StyleParams(padding=28)),
      "cinematic":Text(Paragraph("TRACE / MEASURE / UNDERSTAND",StyleParams=StyleParams(color="#66d3d7",font_size=12,letter_spacing=3)),
        Heading("Small fractions.\nPlanetary context.",level=1),
        Paragraph("Exact supplied records. Visible provenance. No invented certainty."),
        title="Cinematic text",id="cinematic",ThemeParams=ThemeParams(mode="ink",accent="#66d3d7"),
        TypographyParams=TypographyParams(font_family="sans",font_size=28,min_font_size=18,fluid=True,line_height=1.3),
        StyleParams=StyleParams(padding=40,gradient_start="#10232e",gradient_end="#184955",radius=16),
        AnimationParams=AnimationParams(enabled=True,effect="rise",duration=900)),
      "technical":Text(Paragraph("TECHNICAL ANNOTATION",StyleParams=StyleParams(font_size=12,letter_spacing=2,color="#087e8b")),
        Code(text='observation = {"year": 2024, "value": "422.79", "unit": "ppm"}\n# Decimal text remains the supplied authority.\n# This code is displayed, never executed.',language="python",id="code"),
        Paragraph([Span("Supplied numeric witness: ",bold=True),Span("1.0000000000000002 / -0",code=True)]),
        Equation(r"x_{\mathrm{CO_2}}=422.79\times10^{-6}",id="math-note"),
        Footnote(label="Scope",content="The witness is literal decimal text. TextEngine performs no binary64 calculation or rounding.",id="note"),
        title="Technical code and annotations",id="technical",StyleParams=StyleParams(padding=28,border_width=1,border_color="#dce5e9",radius=12))
    }
def build(output):
    output=Path(output);output.mkdir(parents=True,exist_ok=True)
    for name,value in components().items():
        Save(value,output/(name+".json"));Export(Open(output/(name+".json")),output/(name+".html"))
    # Plain host for independent components; no document/report generator.
    embeds=''.join('<section><h2>'+n+'</h2>'+str(Render(v,assets=False))+'</section>' for n,v in components().items())
    (output/"gallery.html").write_text('<!doctype html><html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Independent TextEngine components</title><body><h1>TextEngine / component studies</h1>'+str(Assets())+embeds+'</body></html>',encoding="utf-8")
    Export(Text("A",id="single"),output/"single.html")
if __name__=="__main__":
    import sys
    build(sys.argv[1])
