"""Structured text, native Tiptap editing, and portable documents."""
from __future__ import annotations
from dataclasses import dataclass, asdict
from copy import deepcopy
from importlib.resources import files
from pathlib import Path
from uuid import uuid4
import json, re, math, inspect, html

@dataclass(frozen=True)
class StyleParams:
    show: bool = True
    align: str = "left"
    color: str | None = None
    background: str | None = None
    font_size: int | None = None
    tooltip: str | None = None
@dataclass(frozen=True)
class TypographyParams:
    font_family: str = "serif"
    font_size: int = 18
    line_height: float = 1.75
    max_width: int = 860
@dataclass(frozen=True)
class EditorParams:
    editable: bool = True
    toolbar: bool = True
    navigation: bool = True
@dataclass(frozen=True)
class ThemeParams:
    mode: str = "paper"
    accent: str | None = None

_SCHEMA=json.loads(files(__package__).joinpath('assets/schema.json').read_text(encoding='utf-8'))
def _fail(message): raise ValueError('TEXTENGINE: '+message)
def _obj(value,cls):
    if not isinstance(value,cls): _fail('Use '+cls.__name__+' with named arguments')
    return asdict(value)
def _id(value):
    value=value if value is not None else 'n-'+uuid4().hex
    _scalar(value,'id');return value
def _scalar(v,t):
    if t.startswith('nullable'):
        if v is None:return
        t={'nullableColor':'color','nullableString':'string','nullableSize':'size'}[t]
    ok=False
    if t=='string':ok=isinstance(v,str)
    elif t=='id':ok=isinstance(v,str) and bool(re.fullmatch(r'[A-Za-z][A-Za-z0-9_-]{0,95}',v))
    elif t=='imageUrl' and isinstance(v,str) and re.fullmatch(r'data:image/(?:png|jpeg|webp|gif);base64,[A-Za-z0-9+/]+={0,2}',v):ok=True
    elif t in ('url','imageUrl'):ok=isinstance(v,str) and bool(re.fullmatch(r'(https?://[^\s<>"\x00-\x20]+|mailto:[^\s<>"\x00-\x20]+|#[A-Za-z][A-Za-z0-9_-]*)',v,re.I)) and (t!='imageUrl' or v.lower().startswith('https://'))
    elif t=='color':ok=isinstance(v,str) and bool(re.fullmatch(r'#[0-9a-fA-F]{6}',v))
    elif t=='boolean':ok=type(v) is bool
    elif t in ('level','size','positive','width','lineheight'):
        bounds={'level':(1,6),'size':(10,72),'positive':(1,1000000),'width':(320,1400),'lineheight':(1,2.5)}[t]
        ok=type(v) in (int,float) and math.isfinite(v) and bounds[0]<=v<=bounds[1] and (t=='lineheight' or v==int(v))
    elif t=='align':ok=v in ('left','center','right','justify')
    elif t=='mode':ok=v in ('paper','ink')
    elif t=='font':ok=v in ('serif','sans')
    elif t=='listType':ok=v in (None,'1','a','A','i','I')
    elif t=='target':ok=v in (None,'_blank','_self')
    elif t=='language':ok=v in (None,'plaintext','python','r','javascript','json','sql','bash')
    elif t=='style':_record(v,_SCHEMA['style']);return
    if not ok:_fail('Invalid '+t+' value: '+repr(v))
def _record(v,definition):
    if not isinstance(v,dict) or set(v)-set(definition):_fail('Unknown or malformed configuration')
    for k,x in v.items():_scalar(x,definition[k])
def _inline(content):
    if isinstance(content,str):return [{'type':'text','text':content}] if content else []
    if not isinstance(content,(list,tuple)):_fail('Content must be text or typed inline nodes')
    return deepcopy(list(content))
def _node(node_type,content=None,id=None,style=None,**attrs):
    a={'id':_id(id),'style':_obj(style or StyleParams(),StyleParams)};a.update(attrs)
    n={'type':node_type,'attrs':a}
    if content is not None:n['content']=content
    return n
def Span(text,bold=False,italic=False,underline=False,strike=False,code=False,StyleParams=None):
    if not isinstance(text,str):_fail('Span text must be a string')
    marks=[]
    for key,value in dict(bold=bold,italic=italic,underline=underline,strike=strike,code=code).items():
        if type(value) is not bool:_fail('Formatting flags must be boolean')
        if value:marks.append({'type':key})
    if StyleParams is not None:marks.append({'type':'spanStyle','attrs':{'style':_obj(StyleParams,globals()['StyleParams'])}})
    return {'type':'text','text':text,**({'marks':marks} if marks else {})}
def Link(text,href):
    _scalar(href,'url');n=Span(text);n['marks']=[{'type':'link','attrs':{'href':href,'target':'_blank','rel':'noopener noreferrer'}}];return n
def Paragraph(content='',id=None,StyleParams=None):return _node('paragraph',_inline(content),id,StyleParams)
def Heading(content,level=2,id=None,StyleParams=None):return _node('heading',_inline(content),id,StyleParams,level=level)
def Quote(content,id=None,StyleParams=None):return _node('blockquote',list(content),id,StyleParams)
def List(items,ordered=False,start=1,id=None,StyleParams=None):
    if type(ordered) is not bool:_fail('ordered must be boolean')
    children=[_node('listItem',[Paragraph(x)] if isinstance(x,str) else list(x)) for x in items]
    return _node('orderedList' if ordered else 'bulletList',children,id,StyleParams,**({'start':start,'type':None} if ordered else {}))
def Equation(latex,inline=False,id=None):
    if inline:return {'type':'inlineMath','attrs':{'latex':latex}}
    return _node('blockMath',id=id,latex=latex)
def Code(text,language='plaintext',id=None):return _node('codeBlock',_inline(text),id,language=language)
def Metric(label,value,unit='',uncertainty='',source='',id=None,StyleParams=None):
    # Decimal text is the scientific authority; never coerce it through a float.
    if not isinstance(value,str) or not re.fullmatch(r'[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?',value):_fail('Metric value must be exact decimal text')
    return _node('metric',id=id,style=StyleParams,label=label,value=value,unit=unit,uncertainty=uncertainty,source=source)
def Citation(target,label):return {'type':'citation','attrs':{'target':target,'label':label}}
def Reference(label,content,href,id=None):return _node('reference',_inline(content),id,label=label,href=href)
def Footnote(label,content,id=None):return _node('footnote',_inline(content),id,label=label)
def Disclosure(summary,content,open=False,id=None):return _node('disclosure',list(content),id,summary=summary,open=open)
def Placeholder(kind,label,reference='',id=None):return _node('placeholder',id=id,kind=kind,label=label,reference=reference)
def Image(src,alt,caption='',id=None):return _node('image',id=id,src=src,alt=alt,caption=caption)
def _validate(doc):
    if not isinstance(doc,dict) or set(doc)!=set(['format','version','id','title','theme','typography','editor','content']):_fail('Invalid document envelope')
    if doc['format']!='TextEngine' or type(doc['version']) is not int or doc['version']!=1:_fail('Unsupported format/version')
    _scalar(doc['id'],'id');_scalar(doc['title'],'string')
    for key in ('theme','typography','editor'):
        if set(doc[key])!=set(_SCHEMA[key]):_fail('Incomplete '+key)
        _record(doc[key],_SCHEMA[key])
    ids=set();targets=[]
    def walk(n,role='block'):
        if not isinstance(n,dict) or n.get('type') not in _SCHEMA['nodes'] or set(n)-{'type','attrs','content','marks','text'}:_fail('Invalid node')
        k=n['type'];spec=_SCHEMA['nodes'][k]
        if role=='text' and k!='text' or role=='inline' and not spec.get('inline') or role=='block' and (spec.get('inline') or k=='listItem') or role=='listItem' and k!='listItem':_fail('Invalid child '+k+' in '+role)
        attrs=n.get('attrs',{});_record(attrs,spec['attrs'])
        if set(attrs)!=set(spec['attrs']):_fail('Incomplete node attributes')
        if 'id' in spec['attrs']:
            ident=attrs.get('id');_scalar(ident,'id')
            if ident in ids:_fail('Duplicate identity '+ident)
            ids.add(ident)
        if k=='citation':targets.append(attrs.get('target'))
        if k=='text':
            if not isinstance(n.get('text'),str) or not n['text']:_fail('Empty or malformed text')
        elif 'text' in n:_fail('Unexpected text field')
        for mark in n.get('marks',[]):
            if k!='text' or not isinstance(mark,dict) or set(mark)-{'type','attrs'} or mark.get('type') not in _SCHEMA['marks']:_fail('Invalid text mark')
            _record(mark.get('attrs',{}),_SCHEMA['marks'][mark['type']])
        mode=spec['content'];children=n.get('content',[])
        if not isinstance(children,list):_fail('Invalid node children')
        if mode=='none' and children:_fail('Leaf node cannot contain children')
        if k=='metric' and not re.fullmatch(r'[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?',attrs.get('value','')):_fail('Invalid supplied metric')
        for c in children:walk(c,mode)
        if k=='listItem' and (not children or children[0]['type']!='paragraph'):_fail('List items start with a paragraph')
        if mode in ('block','listItem') and not children:_fail('Container must not be empty')
    root=doc['content']
    if not isinstance(root,dict) or set(root)!={'type','content'} or root['type']!='doc' or not isinstance(root['content'],list) or not root['content']:_fail('Document requires blocks')
    for n in root['content']:walk(n)
    if any(t not in ids for t in targets):_fail('Unresolved citation target')
    return doc
def Text(*content,title='Untitled',id=None,TypographyParams=None,EditorParams=None,ThemeParams=None):
    return _validate({'format':'TextEngine','version':1,'id':_id(id),'title':title,'typography':_obj(TypographyParams or globals()['TypographyParams'](),globals()['TypographyParams']),'editor':_obj(EditorParams or globals()['EditorParams'](),globals()['EditorParams']),'theme':_obj(ThemeParams or globals()['ThemeParams'](),globals()['ThemeParams']),'content':{'type':'doc','content':deepcopy(list(content))}})
def Inspect(document):
    d=_validate(deepcopy(document));nodes=[]
    def walk(n):
        if 'id' in n.get('attrs',{}):nodes.append({'id':n['attrs']['id'],'type':n['type']})
        for c in n.get('content',[]):walk(c)
    walk(d['content']);return {'id':d['id'],'title':d['title'],'nodes':nodes,'document':d}
def Update(document,target,content=None,action='replace',before=None):
    d=_validate(deepcopy(document))
    def locate(n,ident):
        for i,c in enumerate(n.get('content',[])):
            if c.get('attrs',{}).get('id')==ident:return n['content'],i
            found=locate(c,ident)
            if found:return found
    hit=locate(d['content'],target)
    if not hit:_fail('Unknown target '+str(target))
    parent,i=hit
    if action=='replace':
        if not isinstance(content,dict):_fail('replace requires one typed node')
        content=deepcopy(content);content.setdefault('attrs',{})['id']=target;parent[i]=content
    elif action in ('before','after'):
        if content is None:_fail('insert requires content')
        parent.insert(i+(action=='after'),deepcopy(content))
    elif action=='remove':del parent[i]
    elif action=='move':
        if not before or before==target:_fail('move requires a different before identity')
        node=parent.pop(i);dest=locate(d['content'],before)
        if not dest:_fail('Unknown or descendant destination')
        dest[0].insert(dest[1],node)
    else:_fail('Unsupported action')
    return _validate(d)
def Save(document,path):
    d=_validate(deepcopy(document));Path(path).write_text(json.dumps(d,ensure_ascii=False,allow_nan=False,indent=2)+'\n',encoding='utf-8');return str(path)
def Open(path):
    def pairs(items):
        out={}
        for k,v in items:
            if k in out:_fail('Duplicate JSON key')
            out[k]=v
        return out
    return _validate(json.loads(Path(path).read_text(encoding='utf-8'),object_pairs_hook=pairs,parse_constant=lambda x:_fail('Nonfinite JSON')))
def Export(document,path):
    d=_validate(deepcopy(document));assets=files(__package__).joinpath('assets')
    payload=json.dumps(d,ensure_ascii=True,allow_nan=False).replace('<',chr(92)+'u003c').replace('>',chr(92)+'u003e').replace('&',chr(92)+'u0026')
    runtime=assets.joinpath('runtime.js').read_text(encoding='utf-8').replace('</script','<\\/script')
    css=assets.joinpath('style.css').read_text(encoding='utf-8')
    body='<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+html.escape(d['title'])+'</title><style>'+css+'</style><div id="textengine"></div><script type="application/json" id="te-document">'+payload+'</script><script>'+runtime+'</script></html>'
    Path(path).write_text(body,encoding='utf-8');return str(path)
def Discover(operation=None):
    names=['Text','Paragraph','Heading','Span','Link','List','Quote','Equation','Code','Metric','Citation','Reference','Footnote','Disclosure','Placeholder','Image','StyleParams','TypographyParams','EditorParams','ThemeParams','Update','Inspect','Save','Open','Export']
    if operation is not None and operation not in names:_fail('Unknown operation')
    return {n:str(inspect.signature(globals()[n])) for n in names if operation is None or n==operation}
__all__=list(Discover())+['Discover']

# Public help describes semantics as well as signatures.
_HELP = {
"Text":"Build a validated structured document from typed blocks. Configuration uses matching *Params objects; no HTML or executable content is accepted.",
"Paragraph":"Create a paragraph from plain text or an ordered sequence of Span, Link, Citation, and inline Equation nodes.",
"Heading":"Create a heading at level 1 through 6. A stable id supports outline navigation and targeted updates.",
"Span":"Create inline text with explicit formatting flags and optional StyleParams.",
"Link":"Create a safe HTTP(S), mailto, or fragment link; executable URL schemes are refused.",
"List":"Create bullet or ordered items. Items are strings or sequences of typed blocks; ordered lists support an explicit starting number.",
"Quote":"Create a quotation containing typed blocks, without inferring or fetching an attribution.",
"Equation":"Create a KaTeX expression, block by default or inline=True. Typesets supplied LaTeX without analytical computation.",
"Code":"Create a highlighted code block. Supported language identifiers are plaintext, python, r, javascript, json, sql, and bash.",
"Metric":"Present exact supplied decimal text with unit, uncertainty text and source. Values must be strings; no rounding or estimation is performed.",
"Citation":"Link a caller-labelled inline citation to an existing stable Reference or Footnote identity.",
"Reference":"Create an explicit reference with safe URL and caller-supplied content; bibliographic retrieval and numbering are not performed.",
"Footnote":"Create a caller-labelled footnote. Use Citation to link it to prose.",
"Disclosure":"Create an expandable native details section containing typed blocks; open controls its saved presentation state.",
"Placeholder":"Create a labelled component slot. Does not embed or reimplement chart, table, or report engines.",
"Image":"Embed a safe raster data URI or link an HTTPS image, with alternative text and caption. Linked images remain network-dependent.",
"Update":"Return an isolated updated document. Actions: replace, before, after, remove, move. Replacement preserves target identity; move requires before.",
"Inspect":"Return a detached document plus stable node identities. This reads retained Python state, not an independently open browser.",
"Save":"Validate and write the structured TextEngine JSON document in UTF-8. Use browser Save to capture browser edits first.",
"Open":"Read and validate a TextEngine JSON document; rejects duplicate keys and malformed structure.",
"Export":"Write standalone editable HTML with bundled editor, highlighting, KaTeX and fonts. HTTPS image resources remain external.",
"Discover":"Return actual public signatures, optionally for one named operation. No source inspection is required."
}
for _name,_help in _HELP.items():globals()[_name].__doc__=_help
