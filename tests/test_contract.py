from pathlib import Path
from copy import deepcopy
import tempfile, json
import pytest
from textengine import *

def fixture():
    return Text(
        Heading("Observation",level=1,id="h"),
        Paragraph([Span("Exact ",bold=True),Link("source","https://example.org"),Citation("ref","[1]")],id="p"),
        Metric("Supply","1.0000000000000002",unit="m",id="m"),
        Metric("Signed zero","-0",id="z"),
        Equation(r"\frac{x}{y}",id="eq"),
        Disclosure("Methods",[Code('x = "1.0000000000000002"',language="python",id="code")],id="details"),
        Reference("[1]","Source statement","https://example.org",id="ref"),id="doc")

def test_exact_supplied_values_and_detached_update(tmp_path):
    d=fixture();Save(d,tmp_path/'doc.json');assert Open(tmp_path/'doc.json')==d
    updated=Update(d,'p',Paragraph('Edited'))
    assert updated['content']['content'][1]['attrs']['id']=='p'
    assert d['content']['content'][1]['content'][0]['text']=='Exact '
    assert updated['content']['content'][2:]==d['content']['content'][2:]
    out=Inspect(d);out['document']['title']='Mutated';assert d['title']=='Text component'
    Export(updated,tmp_path/'doc.html');h=(tmp_path/'doc.html').read_text(encoding='utf-8')
    assert '1.0000000000000002' in h and '"-0"' in h and 'https://cdn' not in h

def test_insert_move_remove_and_native_structure():
    d=fixture()
    d=Update(d,'p',Paragraph('Inserted',id='new'),'after')
    d=Update(d,'new',action='move',before='h')
    assert d['content']['content'][0]['attrs']['id']=='new'
    d=Update(d,'new',action='remove')
    assert d==fixture_by_ids(d)  # validates a detached identity graph
def fixture_by_ids(d):return Inspect(d)['document']

@pytest.mark.parametrize('bad',[
    lambda d: d.update(unknown=True),
    lambda d: d['theme'].update(accent='red;url(javascript:x)'),
    lambda d: d['content']['content'][2]['attrs'].update(value=1.0000000000000002),
    lambda d: d['content']['content'][1]['content'][1]['marks'][0]['attrs'].update(href='javascript:alert(1)'),
    lambda d: d['content']['content'][1]['content'].append(Citation('missing','[?]')),
    lambda d: d['content']['content'][2]['attrs'].pop('label'),
    lambda d: d['content']['content'].append(deepcopy(d['content']['content'][0])),
    lambda d: d['editor'].update(editable='true'),
])
def test_malformed_document_refused_before_save(tmp_path,bad):
    d=fixture();bad(d)
    with pytest.raises((ValueError,TypeError)):Save(d,tmp_path/'bad.json')
    assert not (tmp_path/'bad.json').exists()

def test_document_script_escape_and_duplicate_key(tmp_path):
    d=Text(Paragraph('</script><script>window.evil=1</script>',id='p'),title='</title><script>evil()</script>',id='doc')
    Export(d,tmp_path/'escape.html')
    h=(tmp_path/'escape.html').read_text(encoding='utf-8')
    assert '</script><script>window.evil=1' not in h
    (tmp_path/'dup.json').write_text('{"format":"bad","format":"TextEngine"}',encoding='utf-8')
    with pytest.raises(ValueError,match='Duplicate'):Open(tmp_path/'dup.json')

def test_explicit_discoverable_signatures_and_no_anonymous_config():
    assert 'font_family' in Discover('TypographyParams')['TypographyParams']
    assert 'before' in Discover('Update')['Update']
    with pytest.raises(ValueError):Text(Paragraph('x'),ThemeParams={'mode':'paper'})
    with pytest.raises(TypeError):ThemeParams(unknown=True)
    with pytest.raises(ValueError):Metric('value',0.5)
    with pytest.raises(ValueError):Update(fixture(),'unknown',Paragraph('bad'))
    with pytest.raises(ValueError):Update(fixture(),'details',action='move',before='code')

def test_character_empty_and_inline_components():
    assert Text("A")['content']['content'][0]['content'][0]['text']=="A"
    assert Text("")['content']['content'][0]['content']==[]
    assert Text(Span("x"),Span("2",superscript=True))['content']['content'][0]['content'][1]['marks'][0]['type']=='superscript'
    with pytest.raises(ValueError):Span("x",superscript=True,subscript=True)

def test_typography_scientific_component_update(tmp_path):
    d=fixture()
    u=Update(d,TypographyParams=TypographyParams(font_family="Georgia,serif",font_size=36,min_font_size=18,fluid=True,FontAxisParams=(FontAxisParams("wght",650),)),StyleParams=StyleParams(gradient_start="#10232e",gradient_end="#184955",padding=20),AnimationParams=AnimationParams(enabled=True,effect="rise"))
    assert u['content']==d['content'] and u['id']==d['id'] and u['typography']!=d['typography']
    Save(u,tmp_path/'updated.json');assert Open(tmp_path/'updated.json')==u
    assert 'data-te-mount' in str(Render(u)) and '<html' not in str(Render(u)).split('<script',1)[0]
    assert u['typography']['FontAxisParams']==[{'tag':'wght','value':650}]

@pytest.mark.parametrize('config',[
    lambda:Text("A",TypographyParams=TypographyParams(font_family="x; color:red")),
    lambda:Text("A",TypographyParams=TypographyParams(FontAxisParams=({"tag":"wght","value":650},))),
    lambda:Text("A",TypographyParams=TypographyParams(FontAxisParams=(FontAxisParams("wght",1),FontAxisParams("wght",2)))),
    lambda:Text("A",StyleParams=StyleParams(offset_x=float('nan'))),
    lambda:Text("A",AnimationParams=AnimationParams(effect="execute")),
    lambda:Update(Text("A"),content=Paragraph("x"),ThemeParams=ThemeParams(mode="ink")),
])
def test_strict_component_configuration(config):
    with pytest.raises((ValueError,TypeError)):config()

def test_no_page_composition_or_placeholder_exports():
    import textengine
    assert 'Placeholder' not in Discover() and not hasattr(textengine,'Placeholder')
    assert set(['Render','FontAxisParams','AnimationParams']) <= set(Discover())

def test_public_styling_equation_identity_and_shared_assets():
    style=StyleParams(color="#087e8b",tooltip="Scope")
    equation=Equation("x",inline=True,id="inline",StyleParams=style)
    d=Text(Paragraph([Span("A"),equation],id="p"))
    assert equation['attrs']['id']=='inline'
    assert Update(d,'inline',Equation("y",inline=True))['content']['content'][0]['content'][1]['attrs']['id']=='inline'
    for node in [Code("x",StyleParams=style),Image("https://example.org/i.png","alt",StyleParams=style),
                 Footnote("1","scope",StyleParams=style),Reference("1","source","https://example.org",StyleParams=style),
                 Disclosure("scope",[Paragraph("text")],StyleParams=style)]:
        assert node['attrs']['style']['tooltip']=="Scope"
        Inspect(Text(node))
    assert len(Link("source","https://example.org",StyleParams=style)['marks'])==2
    html=str(Render(d,assets=False))
    assert 'data-textengine-assets="runtime"' not in html and len(html)<5000
    assert 'data-textengine-assets="runtime"' in str(Assets())
    opened=Open(d);opened['title']="changed";assert d['title']!="changed"
    assert List(["a"],ordered=True,type="A")['attrs']['type']=="A"
    with pytest.raises(ValueError):List(["a"],type="A")

@pytest.mark.parametrize("configuration",[
    lambda:Text("x",StyleParams=StyleParams(gradient_start="#123456")),
    lambda:Text("x",StyleParams=StyleParams(gradient_text=True)),
    lambda:Text("x",TypographyParams=TypographyParams(fluid=True,min_font_size=40,font_size=18)),
])
def test_ineffective_presentation_refused(configuration):
    with pytest.raises(ValueError):configuration()

def test_native_break_and_rule_are_public_content():
    d=Text(Paragraph([Span("First"),Break(),Span("Second")]),Rule(id="rule"))
    assert d['content']['content'][0]['content'][1]['type']=='hardBreak'
    assert d['content']['content'][1]['type']=='horizontalRule'
    assert Update(d,'rule',Rule())['content']['content'][1]['attrs']['id']=='rule'

def test_plain_list_shares_no_mutable_style_or_identity():
    items = List(["1.00", "", "A & B"])["content"]
    children = [item["content"][0] for item in items]
    assert len({n["attrs"]["id"] for n in items + children}) == 6
    assert children[1]["content"] == []
    assert children[0]["content"] == Paragraph("1.00")["content"]
    children[0]["attrs"]["style"]["color"] = "#0099ff"
    assert children[1]["attrs"]["style"] == Paragraph("fresh")["attrs"]["style"]
    assert items[0]["attrs"]["style"]["color"] is None
    assert Paragraph("fresh")["attrs"]["style"]["color"] is None
