"""Structured text, native Tiptap editing, and embeddable text components."""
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
    align: str | None = None
    color: str | None = None
    background: str | None = None
    font_size: int | None = None
    tooltip: str | None = None
    font_family: str = "inherit"
    font_weight: int | None = None
    letter_spacing: float | None = None
    line_height: float | None = None
    direction: str = "inherit"
    text_indent: float = 0
    padding: int = 0
    border_width: int = 0
    border_color: str | None = None
    radius: int = 0
    shadow: bool = False
    gradient_start: str | None = None
    gradient_end: str | None = None
    offset_x: float = 0
    offset_y: float = 0
    gradient_text: bool = False
    text_shadow: bool = False
@dataclass(frozen=True)
class FontAxisParams:
    tag: str
    value: float
@dataclass(frozen=True)
class TypographyParams:
    font_family: str = "serif"
    font_size: int = 18
    line_height: float = 1.75
    max_width: int = 860
    font_weight: int = 400
    letter_spacing: float = 0
    align: str = "left"
    direction: str = "auto"
    min_font_size: int = 16
    fluid: bool = False
    FontAxisParams: tuple[FontAxisParams, ...] = ()
@dataclass(frozen=True)
class EditorParams:
    editable: bool = False
    toolbar: bool = False
    inspector: bool = False
@dataclass(frozen=True)
class AnimationParams:
    enabled: bool = False
    effect: str = "fade"
    duration: int = 700
    delay: int = 0
    iterations: int = 1
    on_update: bool = False
@dataclass(frozen=True)
class ThemeParams:
    mode: str = "paper"
    accent: str | None = None
@dataclass(frozen=True)
class AssetParams:
    fonts: str = "full"
    formats: str = "all"
@dataclass(frozen=True)
class PptxFrameParams:
    """Component box in English Metric Units. Integers only."""
    left: int
    top: int
    width: int
    height: int
    def __post_init__(self):
        _validate_frame(self, "frame")
@dataclass(frozen=True)
class SlideExportParams:
    """How much of a component becomes native PowerPoint objects."""
    fallback: str = "picture"
    picture: str | None = None
    title: bool = False
    caption: bool = False
    alt_text: str | None = None
    values: str = "display"
    sidecar: bool = True
    def __post_init__(self):
        _validate_slide_export(self, "SlideExportParams")
@dataclass(frozen=True)
class SlideTargetParams:
    """An existing deck and a zero-based slide index."""
    path: str
    index: int
    def __post_init__(self):
        _validate_slide_target(self, "SlideTargetParams")

_SCHEMA=json.loads(files(__package__).joinpath('assets/schema.json').read_text(encoding='utf-8'))
def _fail(message): raise ValueError('TEXTENGINE: '+message)
def _slide_fail(code, component_id, part, detail):
    raise ValueError(f"{code}: {component_id}: {part}: {detail}")
def _validate_frame(frame, component_id):
    if not isinstance(frame, PptxFrameParams):
        _slide_fail("SLIDES_FRAME", component_id, "PptxFrameParams", "Use PptxFrameParams with named arguments")
    for part in ("left", "top", "width", "height"):
        value = getattr(frame, part)
        if type(value) is not int:
            _slide_fail("SLIDES_FRAME", component_id, part, "integers in EMU are required")
    if frame.left < 0:
        _slide_fail("SLIDES_FRAME", component_id, "left", "left and top must be zero or positive")
    if frame.top < 0:
        _slide_fail("SLIDES_FRAME", component_id, "top", "left and top must be zero or positive")
    if frame.width <= 0:
        _slide_fail("SLIDES_FRAME", component_id, "width", "width and height must be greater than zero")
    if frame.height <= 0:
        _slide_fail("SLIDES_FRAME", component_id, "height", "width and height must be greater than zero")
    return frame
def _validate_slide_export(options, component_id):
    if options is None:
        options = SlideExportParams()
    if not isinstance(options, SlideExportParams):
        _slide_fail("SLIDES_UNSUPPORTED", component_id, "SlideExportParams", "Use SlideExportParams with named arguments")
    if type(options.fallback) is not str or options.fallback not in ("picture", "refuse"):
        _slide_fail("SLIDES_UNSUPPORTED", component_id, "fallback", "expected picture or refuse")
    if options.picture is not None and type(options.picture) is not str:
        _slide_fail("SLIDES_PICTURE_REQUIRED", component_id, "picture", "path to a PNG is required")
    if type(options.title) is not bool or type(options.caption) is not bool or type(options.sidecar) is not bool:
        _slide_fail("SLIDES_UNSUPPORTED", component_id, "title", "title, caption, and sidecar must be booleans")
    if options.alt_text is not None and type(options.alt_text) is not str:
        _slide_fail("SLIDES_UNSUPPORTED", component_id, "alt_text", "alt_text must be a string or null")
    if type(options.values) is not str or options.values not in ("display", "exact"):
        _slide_fail("SLIDES_UNSUPPORTED", component_id, "values", "expected display or exact")
    return options
def _validate_slide_target(target, component_id):
    if not isinstance(target, SlideTargetParams):
        _slide_fail("SLIDES_TARGET", component_id, "SlideTargetParams", "Use SlideTargetParams with named arguments")
    if type(target.path) is not str or not target.path.lower().endswith(".pptx"):
        _slide_fail("SLIDES_TARGET", component_id, "path", "an existing .pptx path is required")
    if type(target.index) is not int or target.index < 0:
        _slide_fail("SLIDES_TARGET", component_id, "index", "a zero-based integer is required")
    return target
def _export_format(path, format):
    if format is None:
        suffix = Path(path).suffix.lower()
        if suffix == ".html": return "html"
        if suffix == ".pptx": return "pptx"
        _fail("Export format is html or pptx; the extension did not select one")
    if type(format) is not str or format not in ("html", "pptx"):
        _fail("Export format is html or pptx")
    return format
def _obj(value,cls):
    if not isinstance(value,cls): _fail('Use '+cls.__name__+' with named arguments')
    out=asdict(value)
    if cls is TypographyParams:
        if not isinstance(value.FontAxisParams,(tuple,list)) or any(not isinstance(a,FontAxisParams) for a in value.FontAxisParams):_fail("Use FontAxisParams objects")
        out['FontAxisParams']=[asdict(a) for a in value.FontAxisParams]
    return out
def _id(value):
    value=value if value is not None else 'n-'+uuid4().hex
    _scalar(value,'id');return value
def _scalar(v,t):
    if t.startswith('nullable'):
        if v is None:return
        t={'nullableColor':'color','nullableString':'string','nullableSize':'size','nullableAlign':'align','nullableWeight':'weight','nullableSpacing':'spacing','nullableLineheight':'lineheight'}[t]
    ok=False
    if t=='string':ok=isinstance(v,str)
    elif t=='id':ok=isinstance(v,str) and bool(re.fullmatch(r'[A-Za-z][A-Za-z0-9_-]{0,95}',v))
    elif t=='imageUrl' and isinstance(v,str) and re.fullmatch(r'data:image/(?:png|jpeg|webp|gif);base64,[A-Za-z0-9+/]+={0,2}',v):ok=True
    elif t in ('url','imageUrl'):ok=isinstance(v,str) and bool(re.fullmatch(r'(https?://[^\s<>"\x00-\x20]+|mailto:[^\s<>"\x00-\x20]+|#[A-Za-z][A-Za-z0-9_-]*)',v,re.I)) and (t!='imageUrl' or v.lower().startswith('https://'))
    elif t=='color':ok=isinstance(v,str) and bool(re.fullmatch(r'#[0-9a-fA-F]{6}',v))
    elif t=='boolean':ok=type(v) is bool
    elif t in ('level','size','positive','width','lineheight'):
        bounds={'level':(1,6),'size':(1,240),'positive':(1,1000000),'width':(1,4000),'lineheight':(0.8,4)}[t]
        ok=type(v) in (int,float) and math.isfinite(v) and bounds[0]<=v<=bounds[1] and (t=='lineheight' or v==int(v))
    elif t=='align':ok=v in ('left','center','right','justify')
    elif t=='mode':ok=v in ('paper','ink')
    elif t=='font':ok=isinstance(v,str) and bool(re.fullmatch(r"[A-Za-z0-9 ,_'-]{1,120}",v))
    elif t=='fontAxes':
        if not isinstance(v,list):_fail("FontAxisParams must be a sequence")
        for a in v:
            _record(a,_SCHEMA['fontAxis'])
            if set(a)!=set(_SCHEMA['fontAxis']):_fail("Incomplete font axis")
        if len({a['tag'] for a in v})!=len(v):_fail("Duplicate font axis")
        return
    elif t=='axisTag':ok=isinstance(v,str) and bool(re.fullmatch('[A-Za-z0-9]{4}',v))
    elif t=='axisValue':ok=type(v) in (int,float) and math.isfinite(v)
    elif t=='direction':ok=v in ('auto','ltr','rtl','inherit')
    elif t=='effect':ok=v in ('fade','rise','reveal')
    elif t in ('weight','spacing','space','duration'):
        lo,hi={'weight':(100,900),'spacing':(-100,100),'space':(0,120),'duration':(0,60000)}[t]
        ok=type(v) in (int,float) and math.isfinite(v) and lo<=v<=hi
    elif t=='listType':ok=v in (None,'1','a','A','i','I')
    elif t=='target':ok=v in (None,'_blank','_self')
    elif t=='language':ok=v in (None,'plaintext','python','r','javascript','json','sql','bash')
    elif t=='style':
        _record(v,_SCHEMA['style'])
        if set(v)!=set(_SCHEMA['style']):_fail('Incomplete StyleParams')
        return
    if not ok:_fail('Invalid '+t+' value: '+repr(v))
def _record(v,definition):
    if not isinstance(v,dict) or set(v)-set(definition):_fail('Unknown or malformed configuration')
    for k,x in v.items():_scalar(x,definition[k])
    if definition is _SCHEMA['style']:
        if bool(v.get('gradient_start'))!=bool(v.get('gradient_end')):_fail('Supply both gradient colors')
        if v.get('gradient_text') and not v.get('gradient_start'):_fail('Text gradient requires both colors')
    if definition is _SCHEMA['typography'] and v.get('fluid') and v.get('min_font_size',0)>v.get('font_size',0):_fail('Minimum font size exceeds maximum')
def _inline(content):
    if isinstance(content,str):return [{'type':'text','text':content}] if content else []
    if not isinstance(content,(list,tuple)):_fail('Content must be text or typed inline nodes')
    return deepcopy(list(content))
# Each node owns its mapping. All default style fields are immutable scalars.
_DEFAULT_STYLE = _obj(StyleParams(), StyleParams)

def _node(node_type,content=None,id=None,style=None,**attrs):
    a={'id':_id(id),'style':_DEFAULT_STYLE.copy() if style is None else _obj(style,StyleParams)};a.update(attrs)
    n={'type':node_type,'attrs':a}
    if content is not None:n['content']=content
    return n
def Span(text,bold=False,italic=False,underline=False,strike=False,code=False,superscript=False,subscript=False,StyleParams=None):
    if not isinstance(text,str):_fail('Span text must be a string')
    if superscript and subscript:_fail("Choose superscript or subscript")
    marks=[]
    for key,value in dict(bold=bold,italic=italic,underline=underline,strike=strike,code=code,superscript=superscript,subscript=subscript).items():
        if type(value) is not bool:_fail('Formatting flags must be boolean')
        if value:marks.append({'type':key})
    if StyleParams is not None:marks.append({'type':'spanStyle','attrs':{'style':_obj(StyleParams,globals()['StyleParams'])}})
    return {'type':'text','text':text,**({'marks':marks} if marks else {})}
def Link(text,href,StyleParams=None):
    _scalar(href,'url');n=Span(text,StyleParams=StyleParams);n.setdefault('marks',[]).append({'type':'link','attrs':{'href':href,'target':'_self' if href.startswith('#') else '_blank','rel':'noopener noreferrer'}});return n
def Paragraph(content='',id=None,StyleParams=None):return _node('paragraph',_inline(content),id,StyleParams)
def Break():return {'type':'hardBreak'}

def Rule(id=None,StyleParams=None):return _node('horizontalRule',id=id,style=StyleParams)

def Heading(content,level=2,id=None,StyleParams=None):return _node('heading',_inline(content),id,StyleParams,level=level)
def Quote(content,id=None,StyleParams=None):return _node('blockquote',list(content),id,StyleParams)
def List(items,ordered=False,start=1,type=None,id=None,StyleParams=None):
    _scalar(ordered,'boolean')
    if not ordered and (type is not None or start!=1):_fail('Numbering requires an ordered list')
    _scalar(type,'listType')
    children=[_node('listItem',[Paragraph(x)] if isinstance(x,str) else list(x)) for x in items]
    return _node('orderedList' if ordered else 'bulletList',children,id,StyleParams,**({'start':start,'type':type} if ordered else {}))
def Equation(latex,inline=False,id=None,StyleParams=None):
    _scalar(inline,'boolean')
    return _node('inlineMath' if inline else 'blockMath',id=id,style=StyleParams,latex=latex)
def Code(text,language='plaintext',id=None,StyleParams=None):return _node('codeBlock',_inline(text),id,StyleParams,language=language)
def Metric(label,value,unit='',uncertainty='',source='',id=None,StyleParams=None):
    # Decimal text is the scientific authority; never coerce it through a float.
    if not isinstance(value,str) or not re.fullmatch(r'[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][+-]?[0-9]+)?',value):_fail('Metric value must be exact decimal text')
    return _node('metric',id=id,style=StyleParams,label=label,value=value,unit=unit,uncertainty=uncertainty,source=source)
def Citation(target,label):return {'type':'citation','attrs':{'target':target,'label':label}}
def Reference(label,content,href,id=None,StyleParams=None):return _node('reference',_inline(content),id,StyleParams,label=label,href=href)
def Footnote(label,content,id=None,StyleParams=None):return _node('footnote',_inline(content),id,StyleParams,label=label)
def Disclosure(summary,content,open=False,id=None,StyleParams=None):return _node('disclosure',list(content),id,StyleParams,summary=summary,open=open)
def Image(src,alt,caption='',id=None,StyleParams=None):return _node('image',id=id,style=StyleParams,src=src,alt=alt,caption=caption)
def _validate(doc):
    if not isinstance(doc,dict) or set(doc)!=set(['format','version','id','title','theme','typography','editor','style','animation','content']):_fail('Invalid document envelope')
    if doc['format']!='TextEngine' or type(doc['version']) is not int or doc['version']!=3:_fail('Unsupported format/version')
    _scalar(doc['id'],'id');_scalar(doc['title'],'string')
    for key in ('theme','typography','editor','style','animation'):
        _record(doc[key],_SCHEMA[key])
        if set(doc[key])!=set(_SCHEMA[key]):_fail('Incomplete '+key)
    ids=set();targets=[]
    def walk(n,role='block'):
        if not isinstance(n,dict) or not isinstance(n.get('type'),str) or n.get('type') not in _SCHEMA['nodes'] or set(n)-{'type','attrs','content','marks','text'}:_fail('Invalid node')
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
        if not isinstance(n.get('marks',[]),list):_fail('Invalid text marks')
        for mark in n.get('marks',[]):
            if k!='text' or not isinstance(mark,dict) or set(mark)-{'type','attrs'} or not isinstance(mark.get('type'),str) or mark.get('type') not in _SCHEMA['marks']:_fail('Invalid text mark')
            _record(mark.get('attrs',{}),_SCHEMA['marks'][mark['type']])
            required={'link':{'href'},'spanStyle':{'style'}}.get(mark['type'],set())
            if not required<=set(mark.get('attrs',{})):_fail('Incomplete text mark')
        mode=spec['content'];children=n.get('content',[])
        if not isinstance(children,list):_fail('Invalid node children')
        if mode=='none' and children:_fail('Leaf node cannot contain children')
        if k=='metric' and not re.fullmatch(r'[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][+-]?[0-9]+)?',attrs.get('value','')):_fail('Invalid supplied metric')
        for c in children:walk(c,mode)
        if k=='listItem' and (not children or children[0]['type']!='paragraph'):_fail('List items start with a paragraph')
        if mode in ('block','listItem') and not children:_fail('Container must not be empty')
    root=doc['content']
    if not isinstance(root,dict) or set(root)!={'type','content'} or root['type']!='doc' or not isinstance(root['content'],list) or not root['content']:_fail('Document requires blocks')
    for n in root['content']:walk(n)
    if any(t not in ids for t in targets):_fail('Unresolved citation target')
    return doc
def Text(*content,title='Text component',id=None,TypographyParams=None,EditorParams=None,ThemeParams=None,StyleParams=None,AnimationParams=None):
    blocks=[];inline=[]
    def flush():
        if inline:blocks.append(Paragraph(inline.copy()));inline.clear()
    for item in content:
        if isinstance(item,str):inline.extend(_inline(item))
        elif isinstance(item,dict) and _SCHEMA['nodes'].get(item.get('type'),{}).get('inline'):inline.append(item)
        else:flush();blocks.append(item)
    flush()
    if not blocks:blocks=[Paragraph("")]
    d={'format':'TextEngine','version':3,'id':_id(id),'title':title,'content':{'type':'doc','content':deepcopy(blocks)}}
    for key,kind,value in [('typography','TypographyParams',TypographyParams),('editor','EditorParams',EditorParams),('theme','ThemeParams',ThemeParams),('style','StyleParams',StyleParams),('animation','AnimationParams',AnimationParams)]:
        d[key]=_obj(value or globals()[kind](),globals()[kind])
    return _validate(d)

def Inspect(document):
    d=_validate(deepcopy(document));nodes=[]
    def walk(n):
        if 'id' in n.get('attrs',{}):nodes.append({'id':n['attrs']['id'],'type':n['type']})
        for c in n.get('content',[]):walk(c)
    walk(d['content']);return {'id':d['id'],'title':d['title'],'nodes':nodes,'document':d}
def Update(document,target=None,content=None,action='replace',before=None,TypographyParams=None,EditorParams=None,ThemeParams=None,StyleParams=None,AnimationParams=None):
    d=_validate(deepcopy(document))
    configs=[('typography','TypographyParams',TypographyParams),('editor','EditorParams',EditorParams),('theme','ThemeParams',ThemeParams),('style','StyleParams',StyleParams),('animation','AnimationParams',AnimationParams)]
    supplied=[(key,kind,value) for key,kind,value in configs if value is not None]
    if target is None:
        if not supplied:_fail("Specify a target or a named Params configuration")
        if content is not None or action!='replace' or before is not None:_fail("Component configuration cannot contain node actions")
        for key,kind,value in supplied:d[key]=_obj(value,globals()[kind])
        return _validate(d)
    if supplied:_fail("Configure the component separately from a node operation")
    _scalar(target,'id')
    if action not in ('replace','before','after','remove','move'):_fail('Unsupported action')
    if before is not None and action!='move':_fail('before applies only to move')
    if content is not None and action in ('remove','move'):_fail('remove/move cannot contain replacement content')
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
def Open(source):
    if isinstance(source,dict):return _validate(deepcopy(source))
    def pairs(items):
        out={}
        for k,v in items:
            if k in out:_fail('Duplicate JSON key')
            out[k]=v
        return out
    return _validate(json.loads(Path(source).read_text(encoding='utf-8'),object_pairs_hook=pairs,parse_constant=lambda x:_fail('Nonfinite JSON')))
class ComponentHTML:
    """Embeddable HTML. Host templates must explicitly render this trusted library output."""
    def __init__(self,html):self.html=html
    def __str__(self):return self.html
    def _repr_html_(self):return self.html

_BOOTSTRAP = """(()=>{const w=document.currentScript.closest('.textengine-embed');if(!globalThis.TextEngineRuntime)throw Error('TEXTENGINE: Load Assets() once before shared fragments');TextEngineRuntime.mount(w.querySelector('[data-te-mount]'),TextEngineRuntime.parseJSON(w.querySelector('[data-te-value]').textContent));})();"""
_MATH_COMMAND = re.compile(r'\\([A-Za-z@]+)')
_FONT_FACE = re.compile(r'@font-face\{.*?\}')
_FONT_SOURCE = re.compile(r'url\(data:font/[^)]+\) format\("(woff2|woff|truetype)"\)')
_ASSET_CACHE = {}

def _math_table():
    if 'math' not in _ASSET_CACHE:
        _ASSET_CACHE['math'] = json.loads(files(__package__).joinpath('assets/math-fonts.json').read_text(encoding='utf-8'))
    return _ASSET_CACHE['math']

def _style_parts():
    if 'css' not in _ASSET_CACHE:
        css = files(__package__).joinpath('assets/style.css').read_text(encoding='utf-8')
        marker = '.textengine-component{--accent:'
        index = css.find(marker)
        if index < 0: _fail('Bundled stylesheet is missing component rules')
        _ASSET_CACHE.update(css=css, katex=css[:index], component=css[index:], runtime=files(__package__).joinpath('assets/runtime.js').read_text(encoding='utf-8'))
    return _ASSET_CACHE

def _checked_assets(value):
    if value is None: return AssetParams()
    if not isinstance(value, AssetParams): _fail('Use AssetParams with named arguments')
    if value.fonts not in ('full', 'document', 'none'): _fail('AssetParams fonts must be full, document, or none')
    if value.formats not in ('all', 'woff2'): _fail('AssetParams formats must be all or woff2')
    return value

def _expand_math(latex, macros):
    used = set()
    for _ in range(40):
        changed = False
        out = []
        index = 0
        while index < len(latex):
            if latex[index] == '\\':
                match = _MATH_COMMAND.match(latex, index)
                if match:
                    name = match.group(1)
                    if name in macros and name not in used:
                        used.add(name); out.append(macros[name]); changed = True
                    else:
                        out.append(match.group(0))
                    index = match.end()
                    continue
                nxt = latex[index + 1] if index + 1 < len(latex) else ''
                if nxt in macros and nxt not in used:
                    used.add(nxt); out.append(macros[nxt]); changed = True
                    index += 2
                    continue
                out.append('\\')
                index += 1
                continue
            char = latex[index]
            if ord(char) > 127 and char in macros and char not in used:
                used.add(char); out.append(macros[char]); changed = True
            else:
                out.append(char)
            index += 1
        latex = ''.join(out)
        if not changed: return latex
    return None

def _math_latex(document):
    found = []
    def walk(node):
        if isinstance(node, dict):
            if node.get('type') in ('inlineMath', 'blockMath'): found.append(node.get('attrs', {}).get('latex') or '')
            for child in node.get('content') or []: walk(child)
        elif isinstance(node, list):
            for child in node: walk(child)
    if document is not None: walk(document.get('content'))
    return found

def _required_families(document):
    table = _math_table()
    latexes = _math_latex(document)
    if not latexes: return []
    base, sizes, ams = set(table['baseCommands']), set(table['sizeCommands']), set(table['amsCommands'])
    fonts, macros = table['fontCommands'], table['macros']
    unicode_base, unicode_fonts = set(table['unicodeBase']), table['unicodeFonts']
    chosen, need_size = set(table['mathFamilies']), False
    for raw in latexes:
        latex = _expand_math(raw, macros)
        if latex is None: return list(table['families'])
        for char in latex:
            if ord(char) < 128: continue
            if char in unicode_fonts: chosen.update(unicode_fonts[char])
            elif char in unicode_base or char in macros: continue
            else: return list(table['families'])
        for name in _MATH_COMMAND.findall(latex):
            if name in fonts: chosen.update(fonts[name])
            elif name in ams: chosen.add('KaTeX_AMS')
            elif name in base or name in macros or name in sizes: pass
            else: return list(table['families'])
            if name in sizes: need_size = True
    if need_size: chosen.update(table['sizeFamilies'])
    return [family for family in table['families'] if family in chosen]

def _filter_katex(katex, families, formats):
    wanted, allowed = set(families), set(formats)
    out, position = [], 0
    for match in _FONT_FACE.finditer(katex):
        out.append(katex[position:match.start()])
        block = match.group(0)
        family = re.search(r'font-family:([^;}]+)', block)
        family = family.group(1).strip().strip('"') if family else ''
        if family in wanted:
            selected = [source.group(0) for source in _FONT_SOURCE.finditer(block) if source.group(1) in allowed]
            if selected: out.append(block[:block.find('src:')] + 'src:' + ','.join(selected) + '}')
        position = match.end()
    out.append(katex[position:])
    return ''.join(out)

def _select_style(document, params):
    parts = _style_parts()
    if params.fonts == 'full' and params.formats == 'all': return parts['css'], 'full', 'all'
    if params.fonts == 'none': return parts['component'], 'none', 'none'
    if params.fonts == 'full':
        families, label = list(_math_table()['families']), 'full'
    else:
        families = _required_families(document)
        label = 'none' if not families else ' '.join(families)
    if not families: return parts['component'], 'none', 'none'
    formats = ('woff2', 'woff', 'truetype') if params.formats == 'all' else ('woff2',)
    return _filter_katex(parts['katex'], families, formats) + parts['component'], label, params.formats

def _asset_html(document, params):
    css, families, formats = _select_style(document, params)
    runtime = _style_parts()['runtime'].replace('</script', '<\\\\/script')
    return '<style data-textengine-assets="style" data-textengine-font-families="'+families+'" data-textengine-font-formats="'+formats+'">'+css+'</style><script data-textengine-assets="runtime">'+runtime+'</script>'

def Assets(document=None, AssetParams=None):
    params = _checked_assets(AssetParams)
    if document is not None: document = _validate(deepcopy(document))
    if params.fonts == 'document' and document is None: _fail("fonts='document' requires the component whose assets are required")
    if params.fonts == 'none' and _math_latex(document): _fail('fonts=none omits mathematical fonts required by this component')
    return ComponentHTML(_asset_html(document, params))

def Render(document, assets=True, AssetParams=None):
    _scalar(assets, 'boolean')
    if AssetParams is not None and assets is not True: _fail('AssetParams applies when assets are included')
    d = _validate(deepcopy(document))
    payload = json.dumps(d, ensure_ascii=True, allow_nan=False).replace('<', chr(92)+'u003c').replace('>', chr(92)+'u003e').replace('&', chr(92)+'u0026')
    return ComponentHTML('<div class="textengine-embed">'+( _asset_html(d, _checked_assets(AssetParams)) if assets else '')+'<div data-te-mount></div><script type="application/json" data-te-value>'+payload+'</script><script>'+_BOOTSTRAP+'</script></div>')

def Export(document, path, AssetParams=None, format=None, PptxFrameParams=None, SlideExportParams=None):
    chosen = _export_format(path, format)
    if chosen == "html":
        if PptxFrameParams is not None or SlideExportParams is not None:
            _fail("PptxFrameParams and SlideExportParams apply to PowerPoint export")
        d = _validate(deepcopy(document))
        body = '<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+html.escape(d['title'])+'</title><body>'+str(Render(d, AssetParams=AssetParams))+'</body></html>'
        Path(path).write_text(body, encoding='utf-8'); return str(path)
    if AssetParams is not None:
        _fail("AssetParams applies to HTML export")
    from textengine.slides import export_pptx
    return export_pptx(document, path, PptxFrameParams, SlideExportParams)

def AddToSlide(document, slide, PptxFrameParams, SlideExportParams=None):
    from textengine.slides import add_to_slide
    return add_to_slide(document, slide, PptxFrameParams, SlideExportParams)

def Discover(operation=None):
    names=['Text','Paragraph','Break','Rule','Heading','Span','Link','List','Quote','Equation','Code','Metric','Citation','Reference','Footnote','Disclosure','Image','StyleParams','TypographyParams','FontAxisParams','EditorParams','ThemeParams','AnimationParams','AssetParams','PptxFrameParams','SlideExportParams','SlideTargetParams','Assets','Render','Update','Inspect','Save','Open','AddToSlide','Export']
    if operation is not None and operation not in names:_fail('Unknown operation')
    return {n:str(inspect.signature(globals()[n])) for n in names if operation is None or n==operation}
__all__=list(Discover())+['Discover']

# Public help describes semantics as well as signatures.
_HELP = {
"StyleParams":"Node/container presentation. show controls visibility; nullable typography inherits. Explicit component StyleParams overrides TypographyParams defaults, and node/span settings win locally. Supply both gradient colors; metric font settings affect its displayed value.",
"TypographyParams":"Component typography defaults. fluid enables responsive sizing between min_font_size and font_size. FontAxisParams is a typed sequence; custom fonts remain host resources. Explicit StyleParams typography wins over these defaults.",
"EditorParams":"Control direct editing, toolbar, and local property inspector. Read-only still permits host updates. Inline and block math share click/keyboard editing when the inspector is enabled.",
"ThemeParams":"Select paper or ink and an optional six-digit hex accent; no global theme registration is performed.",
"Text":"Build one text component from strings, rich inline content or typed blocks. Configuration uses matching *Params objects; no HTML or executable content is accepted.",
"Paragraph":"Create a paragraph from plain text or an ordered sequence of Span, Link, Citation, and inline Equation nodes.",
"Break":"Create one native inline hard break, without inventing another paragraph.",
"Rule":"Create a native horizontal rule with stable identity and optional StyleParams.",
"Heading":"Create a heading at level 1 through 6. A stable id supports scoped citations and targeted updates.",
"Span":"Create inline text with explicit formatting flags and optional StyleParams.",
"Link":"Create a safe HTTP(S), mailto, or fragment link; executable URL schemes are refused.",
"List":"Create bullet or ordered items. Items are strings or sequences of typed blocks; ordered lists support start and native type (1, a, A, i, I); numbering on a bullet list refuses.",
"Quote":"Create a quotation containing typed blocks, without inferring or fetching an attribution.",
"Equation":"Create a typeset LaTeX expression, block by default or inline=True. Both support native click-to-edit properties. The expression is the LaTeX you supply.",
"Code":"Create a highlighted code block. Supported language identifiers are plaintext, python, r, javascript, json, sql, and bash.",
"Metric":"Present exact supplied decimal text with unit, uncertainty text and source. Values must be strings; no rounding or estimation is performed.",
"Citation":"Link a caller-labelled inline citation to an existing stable Reference or Footnote identity.",
"Reference":"Create an explicit reference with safe URL and caller-supplied content; bibliographic retrieval and numbering are not performed.",
"Footnote":"Create a caller-labelled footnote. Use Citation to link it to prose.",
"Disclosure":"Create an expandable native details section containing typed blocks; open controls its saved presentation state.",
"Image":"Embed a safe raster data URI or link an HTTPS image, with alternative text and caption. Linked images remain network-dependent.",
"Update":"Return an isolated updated component; named Params replace whole component configurations. Actions: replace, before, after, remove, move. Replacement preserves target identity; move requires before.",
"Inspect":"Return a detached component value plus stable node identities. This reads retained Python state, not an independently open browser.",
"Save":"Validate and write the structured TextEngine JSON component in UTF-8. Use browser Save to capture browser edits first.",
"Open":"Restore a validated, detached component from a file path or decoded browser snapshot. Files reject duplicate keys and malformed structure.",
"AssetParams":"Select the font files and formats embedded by Assets, Render, and Export. fonts is full, document, or none. formats is all or woff2. full with all is the portable default. document keeps only the math-font families required by the supplied component. none is prose and code without mathematics. The editor runtime stays complete.",
"Assets":"Return trusted runtime and stylesheet HTML. AssetParams selects font files. fonts='document' requires the component. Render(component, assets=False) emits a lightweight fragment; load Assets before mounting it.",
"Render":"Return embeddable HTML with an independent editor. The default includes the full stylesheet. Pass AssetParams to embed only the fonts that component needs.",
"FontAxisParams":"One supplied four-character OpenType variation axis and finite value. The caller provides an installed or host-loaded variable font; no font is downloaded.",
"AnimationParams":"Configure native fade/rise/reveal animation. Reduced motion is always respected; no text or scientific values are changed.",
"Export":"Write one component. format=None follows the file extension. html is the standalone HTML carrier and is unchanged. pptx writes one editable 16:9 slide through AddToSlide when textengine-py[slides] is installed, and returns the slides/1 manifest. AssetParams applies only to HTML. Metric values are copied as supplied text.",
"PptxFrameParams":"Integer English Metric Units for the component box. left and top are zero or positive. width and height are greater than zero. Floats, booleans, and missing values refuse. The component is not drawn outside this box.",
"SlideExportParams":"Native PowerPoint mapping options. fallback is picture or refuse. picture is a PNG from TextEngine's own renderer when a part has no native object. title and caption are off by default so a host can draw them. values is accepted and ignored; metric text stays the exact supplied decimal. sidecar embeds the native document when true.",
"SlideTargetParams":"An existing .pptx path and a zero-based slide index. AddToSlide opens that deck, adds one component, and saves it atomically. R always uses this object. Python also accepts a live Slide from the slides extra.",
"AddToSlide":"Write one text component into a live Slide from the slides extra, or a SlideTargetParams deck. Returns the slides/1 manifest. Does not add slides or change slide size, masters, or other shapes. Requires textengine-py[slides]. The executor recorded in the manifest is Python.",
"Discover":"Return actual public signatures, optionally for one named operation. No source inspection is required."
}
for _name,_help in _HELP.items():globals()[_name].__doc__=_help
