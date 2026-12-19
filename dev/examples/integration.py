"""Small host integration example. All text uses installed public TextEngine APIs."""
from pathlib import Path
import argparse,base64,struct,zlib
from textengine import *

def raster():
    def chunk(tag,value):
        return struct.pack(">I",len(value))+tag+value+struct.pack(">I",zlib.crc32(tag+value)&0xffffffff)
    data=b"\x89PNG\r\n\x1a\n"+chunk(b"IHDR",struct.pack(">IIBBBBB",2,1,8,2,0,0,0))+chunk(b"IDAT",zlib.compress(b"\x00\x08\x7e\x8b\x66\xd3\xd7"))+chunk(b"IEND",b"")
    return "data:image/png;base64,"+base64.b64encode(data).decode()

def all_content():
    return Text(
        Heading("Content, intact.",level=1,id="heading"),
        Rule(id="rule"),
        Paragraph([Span("Bold",bold=True),Span(" italic",italic=True),Span(" underline",underline=True),Span(" strike",strike=True),Span(" code",code=True),Span(" 2",superscript=True),Span(" 2",subscript=True),Break(),Link(text=" safe source",href="https://gml.noaa.gov",StyleParams=StyleParams(color="#087e8b")),Citation(target="reference",label="1"),Citation(target="footnote",label="a")],id="rich"),
        Paragraph([Span("Inline equation: "),Equation("x^2+y^2",inline=True,id="inline-equation",StyleParams=StyleParams(color="#087e8b"))],id="inline-parent"),
        Equation(r"\frac{x}{y}",id="block-equation"),
        List(["First","Second"],ordered=True,type="A",start=3,id="ordered"),
        List(["Bullet","Another"],id="bullets"),
        Quote([Paragraph("A deliberately supplied quotation, not an attributed external quote.")],id="quote"),
        Metric(label="Exact decimal",value="1.0000000000000002",unit="m",uncertainty="Supplied, not inferred",id="metric"),
        Metric(label="Signed zero",value="-0",id="zero"),
        Code(text='value = "1.0000000000000002"',language="python",id="code"),
        Image(src=raster(),alt="Two authored teal pixels",caption="Local raster marker",id="image"),
        Disclosure(summary="Scope",content=[Paragraph("Expand with keyboard or mouse.")],id="disclosure"),
        Reference(label="1",content="NOAA GML source link",href="https://gml.noaa.gov",id="reference"),
        Footnote(label="a",content="Footnote remains caller-labelled.",id="footnote"),
        id="all-content",title="All supported content",
        EditorParams=EditorParams(editable=True,toolbar=True,inspector=True),
        StyleParams=StyleParams(padding=20),
        TypographyParams=TypographyParams(font_family="sans",font_size=18),
    )

def build(output,table=False):
    output=Path(output);output.mkdir(parents=True,exist_ok=True)
    (output/"image-uri.txt").write_text(raster(),encoding="utf-8")
    component=all_content()
    Save(component,output/"capabilities.json")
    Export(component,output/"capabilities.html")
    first=Text(Paragraph([Span("Inline "),Equation("x^2",inline=True,id="inline-edit"),Link(text="Host control",href="#host-button")],id="text"),
        id="first",title="First text",EditorParams=EditorParams(editable=True,toolbar=True,inspector=True),
        StyleParams=StyleParams(padding=16,border_width=1,border_color="#dce5e9"))
    second=Text(Metric(label="Exact witness",value="1.0000000000000002",id="value"),id="second",title="Second text",
        ThemeParams=ThemeParams(mode="ink"),StyleParams=StyleParams(padding=16))
    external=""
    if table:
        import tableengine as tb
        import polars as pl
        supplied=tb.Table(pl.DataFrame({"Observation":["a","b"],"Value":["1.0000000000000002","-0"]}))
        assets=tb.grid_assets()
        external="<style>"+Path(assets["style"]).read_text(encoding="utf-8")+"</style>"
        for key in ["script","boot"]:
            external+="<script>"+Path(assets[key]).read_text(encoding="utf-8").replace("</script","<\\/script")+"</script>"
        external+=tb.Render(supplied,embed=True,id="external-table")
    host='<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Host coexistence</title><body><button id="host-button" style="background:rgb(210,40,100);padding:11px;color:white">Host-owned control</button>'+str(Assets())+str(Render(first,assets=False))+str(Render(second,assets=False))+external+'</body></html>'
    (output/"host.html").write_text(host,encoding="utf-8")

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("output")
    parser.add_argument("--table",action="store_true",help="Include an already installed TableEngine using its public shared-asset API")
    args=parser.parse_args();build(args.output,args.table)
