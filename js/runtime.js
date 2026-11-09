import {Editor,Node,Mark,Extension} from '@tiptap/core';
import StarterKit from '@tiptap/starter-kit';
import {EditorState} from '@tiptap/pm/state';
import Mathematics from '@tiptap/extension-mathematics';
import CodeBlockLowlight from '@tiptap/extension-code-block-lowlight';
import UniqueID from '@tiptap/extension-unique-id';
import {common,createLowlight} from 'lowlight';
import schema from '../schema.json';
const clone=x=>structuredClone(x), fail=m=>{throw new Error('TEXTENGINE: '+m);};
const defaultStyle={show:true,align:'left',color:null,background:null,font_size:null,tooltip:null};
function scalar(v,t){
 if(t.startsWith('nullable')){if(v===null)return;t={nullableColor:'color',nullableString:'string',nullableSize:'size'}[t];}
 let ok=false;
 if(t==='string')ok=typeof v==='string';
 else if(t==='id')ok=typeof v==='string'&&/^[A-Za-z][A-Za-z0-9_-]{0,95}$/.test(v);
 else if(t==='imageUrl'&&typeof v==='string'&&/^data:image\/(png|jpeg|webp|gif);base64,[A-Za-z0-9+/]+={0,2}$/.test(v))ok=true;
 else if(t==='url'||t==='imageUrl')ok=typeof v==='string'&&/^(https?:\/\/[^\s<>"\x00-\x20]+|mailto:[^\s<>"\x00-\x20]+|#[A-Za-z][A-Za-z0-9_-]*)$/i.test(v)&&(t!=='imageUrl'||v.startsWith('https://'));
 else if(t==='color')ok=typeof v==='string'&&/^#[\da-f]{6}$/i.test(v);
 else if(t==='boolean')ok=typeof v==='boolean';
 else if(['level','size','positive','width','lineheight'].includes(t)){const [lo,hi]={level:[1,6],size:[10,72],positive:[1,1e6],width:[320,1400],lineheight:[1,2.5]}[t];ok=typeof v==='number'&&Number.isFinite(v)&&v>=lo&&v<=hi&&(t==='lineheight'||Number.isInteger(v));}
 else if(t==='align')ok=['left','center','right','justify'].includes(v);
 else if(t==='mode')ok=['paper','ink'].includes(v);
 else if(t==='font')ok=['serif','sans'].includes(v);
 else if(t==='listType')ok=[null,'1','a','A','i','I'].includes(v);
 else if(t==='target')ok=[null,'_self','_blank'].includes(v);
 else if(t==='language')ok=[null,'plaintext','python','r','javascript','json','sql','bash'].includes(v);
 else if(t==='style'){record(v,schema.style);return;}
 if(!ok)fail('Invalid '+t);
}
function record(v,spec){if(!v||Array.isArray(v)||typeof v!=='object'||Object.keys(v).some(k=>!Object.hasOwn(spec,k)))fail('Malformed or unknown configuration');for(const [k,x] of Object.entries(v))scalar(x,spec[k]);}
export function validate(d){
 if(!d||Object.keys(d).sort().join()!==['format','version','id','title','theme','typography','editor','content'].sort().join()||d.format!=='TextEngine'||d.version!==1)fail('Invalid document envelope');
 scalar(d.id,'id');scalar(d.title,'string');for(const k of ['theme','typography','editor']){record(d[k],schema[k]);if(Object.keys(d[k]).length!==Object.keys(schema[k]).length)fail('Incomplete '+k);}
 const ids=new Set(),targets=[];
 function walk(n,role='block'){
 const spec=schema.nodes[n?.type];if(!spec||Object.keys(n).some(k=>!['type','attrs','content','marks','text'].includes(k)))fail('Unknown node');
 if((role==='block'&&(spec.inline||n.type==='listItem'))||(role==='inline'&&!spec.inline)||(role==='text'&&n.type!=='text')||(role==='listItem'&&n.type!=='listItem'))fail('Invalid child');
 const a=n.attrs||{};record(a,spec.attrs);if(Object.keys(a).length!==Object.keys(spec.attrs).length)fail('Incomplete node attributes');
 if('id'in spec.attrs){scalar(a.id,'id');if(ids.has(a.id))fail('Duplicate identity');ids.add(a.id);}
 if(n.type==='citation')targets.push(a.target);
 if(n.type==='text'){if(typeof n.text!=='string'||!n.text)fail('Empty text');}else if('text'in n)fail('Unexpected text');
 if(n.type==='metric'&&!(typeof a.value==='string'&&/^[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?$/.test(a.value)))fail('Metric must contain supplied decimal text');
 for(const m of n.marks||[]){if(n.type!=='text'||!schema.marks[m.type]||Object.keys(m).some(k=>!['type','attrs'].includes(k)))fail('Invalid mark');record(m.attrs||{},schema.marks[m.type]);}
 const cs=n.content||[];if(!Array.isArray(cs)||(spec.content==='none'&&cs.length))fail('Invalid children');for(const c of cs)walk(c,spec.content);
 if(['block','listItem'].includes(spec.content)&&!cs.length)fail('Empty container');if(n.type==='listItem'&&cs[0]?.type!=='paragraph')fail('Invalid list item');
 }
 if(d.content?.type!=='doc'||Object.keys(d.content).sort().join()!=='content,type'||!Array.isArray(d.content.content)||!d.content.content.length)fail('Empty document');
 for(const n of d.content.content)walk(n);if(targets.some(t=>!ids.has(t)))fail('Unresolved citation');return d;
}
function cssStyle(s){s=s||defaultStyle;const a=[];if(!s.show)a.push('display:none');if(s.align)a.push('text-align:'+s.align);if(s.color)a.push('color:'+s.color);if(s.background)a.push('background:'+s.background);if(s.font_size)a.push('font-size:'+s.font_size+'px');return a.join(';');}
const Identity=UniqueID.extend({addGlobalAttributes(){return this.parent().map(g=>({...g,attributes:{...g.attributes,id:{...g.attributes.id,renderHTML:a=>({id:a.id,'data-id':a.id})}}}));}});
const blocks=Object.keys(schema.nodes).filter(k=>'id'in schema.nodes[k].attrs);
const Presentation=Extension.create({name:'presentation',addGlobalAttributes(){return [{types:blocks,attributes:{style:{default:defaultStyle,parseHTML:()=>defaultStyle,renderHTML:a=>({style:cssStyle(a.style),title:a.style?.tooltip||null})}}}];}});
const SpanStyle=Mark.create({name:'spanStyle',addAttributes(){return {style:{default:defaultStyle,parseHTML:()=>defaultStyle}};},parseHTML(){return [{tag:'span[data-te-style]'}];},renderHTML({HTMLAttributes}){return ['span',{'data-te-style':'true',style:cssStyle(HTMLAttributes.style),title:HTMLAttributes.style?.tooltip||null},0];}});
function custom(name,{inline=false,content=null,atom=false,tag='div',render}){
 const attrs=Object.fromEntries(Object.keys(schema.nodes[name].attrs).filter(k=>!['id','style'].includes(k)).map(k=>[k,{default:k==='open'?false:''}]));
 return Node.create({name,group:inline?'inline':'block',inline,atom,selectable:true,draggable:!inline,content:content||undefined,addAttributes(){return attrs;},parseHTML(){return [{tag:tag+'[data-te-type="'+name+'"]'}];},renderHTML({node,HTMLAttributes}){return render(node,{'data-te-type':name,...HTMLAttributes});}});
}
const Metric=custom('metric',{atom:true,render:(n,a)=>['figure',a,['figcaption',{class:'metric-label'},n.attrs.label],['div',{class:'metric-number'},n.attrs.value,['span',{class:'metric-unit'},' '+n.attrs.unit]],['p',{class:'metric-uncertainty'},n.attrs.uncertainty],['p',{class:'metric-source'},n.attrs.source]]});
const Citation=custom('citation',{inline:true,atom:true,tag:'a',render:(n,a)=>['a',{...a,href:'#'+n.attrs.target,target:'_self',class:'citation',title:'Jump to reference '+n.attrs.label},n.attrs.label]});
const Reference=custom('reference',{content:'inline*',render:(n,a)=>['div',{...a,class:'reference'},['a',{href:n.attrs.href,target:'_blank',rel:'noopener noreferrer'},n.attrs.label],['div',{},0]]});
const Footnote=custom('footnote',{content:'inline*',render:(n,a)=>['aside',{...a,class:'footnote'},['strong',{},n.attrs.label],['div',{},0]]});
const Disclosure=custom('disclosure',{content:'block+',tag:'details',render:(n,a)=>['details',{...a,open:n.attrs.open||null},['summary',{contenteditable:'false',tabindex:'0'},n.attrs.summary],['div',{class:'disclosure-content'},0]]});
const Placeholder=custom('placeholder',{atom:true,render:(n,a)=>['figure',{...a,class:'placeholder'},['div',{},n.attrs.kind.toUpperCase()],['strong',{},n.attrs.label],['p',{},n.attrs.reference||'Component placeholder; no analytical engine is embedded.']]});
const Image=custom('image',{atom:true,tag:'figure',render:(n,a)=>['figure',a,['img',{src:n.attrs.src,alt:n.attrs.alt,loading:'lazy',referrerpolicy:'no-referrer'}],['figcaption',{},n.attrs.caption]]});
function element(tag,attrs={},text){const e=document.createElement(tag);for(const [k,v]of Object.entries(attrs))e.setAttribute(k,v);if(text!==undefined)e.textContent=text;return e;}
function download(name,content,type){const blob=new Blob([content],{type}),a=element('a',{download:name,href:URL.createObjectURL(blob)});a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000);}
const initialHTML=document.documentElement.outerHTML;
export function mount(root,documentValue){
 let envelope=clone(validate(documentValue)),revision=0,editor,status;
 root.className='te-app';root.id=envelope.id;
 const bar=element('header',{class:'te-bar'}),brand=element('div',{class:'te-brand'},'TEXTENGINE / FIELD NOTES'),toolbar=element('div',{class:'te-toolbar',role:'toolbar','aria-label':'Document tools'});
 const shell=element('div',{class:'te-shell'}),nav=element('nav',{'aria-label':'Document outline'}),paper=element('main',{class:'te-paper'}),host=element('div'),side=element('aside',{class:'te-inspector','aria-label':'Selected block properties'});
 status=element('output',{'aria-live':'polite',class:'te-status'},'Ready');bar.append(brand,status,toolbar);paper.append(host);shell.append(nav,paper,side);root.append(bar,shell);
 function say(s){status.textContent=s;}
 function snapshot(){const d=clone(envelope);d.content=editor.getJSON();return validate(d);}
 function renderNavigation(){nav.replaceChildren(element('p',{class:'eyebrow'},'IN THIS DOCUMENT'));editor.state.doc.descendants((n)=>{if(n.type.name==='heading'){const a=element('a',{href:'#'+n.attrs.id},n.textContent);a.style.paddingLeft=(n.attrs.level-1)*10+'px';nav.append(a);}});}
 function selected(){let found=null;const sel=editor.state.selection;if(sel.node?.attrs.id)return {node:sel.node,pos:sel.from};for(let depth=sel.$from.depth;depth>0;depth--){const n=sel.$from.node(depth);if(n.attrs.id){found={node:n,pos:sel.$from.before(depth)};break;}}return found;}
 function inspector(){
 side.replaceChildren(element('p',{class:'eyebrow'},'BLOCK INSPECTOR'));const hit=selected();if(!hit){side.append(element('p',{},'Select text or a structured block.'));return;}
 side.append(element('h3',{},hit.node.type.name),element('code',{},hit.node.attrs.id));
 for(const [key,value]of Object.entries(hit.node.attrs)){
 if(['id','style'].includes(key))continue;
 const label=element('label',{},key),input=element(typeof value==='boolean'?'input':'textarea',{'aria-label':key});if(typeof value==='boolean'){input.type='checkbox';input.checked=value;}else input.value=value??'';
 input.disabled=!envelope.editor.editable;
 input.onchange=()=>{try{const attrs={...hit.node.attrs,[key]:input.type==='checkbox'?input.checked:(['level','start'].includes(key)?Number(input.value):input.value)};const replacement=hit.node.toJSON();replacement.attrs=attrs;api.Update(hit.node.attrs.id,replacement);say('Updated '+key);}catch(e){say(e.message);}};
 label.append(input);side.append(label);
 }
 side.append(element('p',{},'Text edits use the editor. Supplied metric values remain exact decimal strings.'));
 }
 function applyAppearance(){document.title=envelope.title;root.id=envelope.id;for(const b of toolbar.querySelectorAll('button'))b.disabled=!envelope.editor.editable&&!['Copy text','Theme','Save','Reopen','Export HTML'].includes(b.textContent);root.dataset.theme=envelope.theme.mode;root.style.setProperty('--accent',envelope.theme.accent||(envelope.theme.mode==='ink'?'#66d3d7':'#087e8b'));root.style.setProperty('--body-size',envelope.typography.font_size+'px');root.style.setProperty('--leading',envelope.typography.line_height);root.style.setProperty('--paper-width',envelope.typography.max_width+'px');root.style.setProperty('--body-font',envelope.typography.font_family==='serif'?'Georgia,serif':'system-ui,sans-serif');nav.hidden=!envelope.editor.navigation;toolbar.hidden=!envelope.editor.toolbar;}
 editor=new Editor({element:host,editable:envelope.editor.editable,extensions:[StarterKit.configure({codeBlock:false,link:{openOnClick:false,HTMLAttributes:{rel:'noopener noreferrer',target:'_blank'}}}),Mathematics.configure({katexOptions:{trust:false,throwOnError:false,strict:'warn',maxExpand:1000}}),CodeBlockLowlight.configure({lowlight:createLowlight(common)}),Presentation,SpanStyle,Metric,Citation,Reference,Footnote,Disclosure,Placeholder,Image,Identity.configure({types:blocks,generateID:()=> 'n-'+crypto.randomUUID().replaceAll('-','')})],content:envelope.content,editorProps:{attributes:{'aria-label':'Document editor',spellcheck:'true'}},onUpdate:()=>{revision++;renderNavigation();say('Edited / revision '+revision);},onSelectionUpdate:()=>inspector()});
 function locate(id){let result;editor.state.doc.descendants((node,pos)=>{if(node.attrs.id===id)result={node,pos};});if(!result)fail('Unknown target '+id);return result;}
 function nextDocument(target,content,action,before){const d=snapshot();function find(n,id){for(let i=0;i<(n.content||[]).length;i++){if(n.content[i].attrs?.id===id)return [n.content,i];const x=find(n.content[i],id);if(x)return x;}}const hit=find(d.content,target);if(!hit)fail('Unknown target');const [a,i]=hit;
 if(action==='replace'){content=clone(content);content.attrs={...content.attrs,id:target};a[i]=content;}
 else if(action==='before'||action==='after')a.splice(i+(action==='after'?1:0),0,clone(content));
 else if(action==='remove')a.splice(i,1);
 else if(action==='move'){if(target===before)fail('Invalid move destination');const [n]=a.splice(i,1),dest=find(d.content,before);if(!dest)fail('Unknown or descendant destination');dest[0].splice(dest[1],0,n);}
 else fail('Unsupported action');validate(d);return d;}
 const api={
 editor,
 Inspect:()=>({revision,document:snapshot(),selection:{from:editor.state.selection.from,to:editor.state.selection.to},engine:'Tiptap 3.33.0'}),
 Update:(target,content=null,action='replace',before=null)=>{
 if(!envelope.editor.editable)fail('Document is read-only');
 nextDocument(target,content,action,before);const hit=locate(target);let tr=editor.state.tr;
 if(action==='replace'){const n=clone(content);n.attrs={...n.attrs,id:target};tr=tr.replaceWith(hit.pos,hit.pos+hit.node.nodeSize,editor.schema.nodeFromJSON(n));}
 else if(action==='before'||action==='after')tr=tr.insert(hit.pos+(action==='after'?hit.node.nodeSize:0),editor.schema.nodeFromJSON(content));
 else if(action==='remove')tr=tr.delete(hit.pos,hit.pos+hit.node.nodeSize);
 else {const dest=locate(before);tr=tr.delete(hit.pos,hit.pos+hit.node.nodeSize);tr=tr.insert(tr.mapping.map(dest.pos),hit.node);}
 editor.view.dispatch(tr);inspector();return {status:'applied',revision,target};
 },
 Save:()=>{const value=snapshot();download('document.textengine.json',JSON.stringify(value,null,2),'application/json');say('Downloaded document JSON');return value;},
 Open:(value)=>{const next=clone(validate(value));const native=editor.schema.nodeFromJSON(next.content);native.check();envelope=next;editor.view.updateState(EditorState.create({schema:editor.schema,doc:native,plugins:editor.state.plugins}));revision++;editor.setEditable(next.editor.editable);applyAppearance();renderNavigation();inspector();say('Reopened document');return {status:'opened',revision};},
 Export:()=>{const dom=new DOMParser().parseFromString(initialHTML,'text/html');dom.querySelector('#te-document').textContent=JSON.stringify(snapshot()).replaceAll('<','\\u003c');download('document.html','<!doctype html>'+dom.documentElement.outerHTML,'text/html');say('Downloaded standalone HTML');},
 Theme:(mode)=>{scalar(mode,'mode');envelope.theme.mode=mode;applyAppearance();say('Theme '+mode);},
 };
 const file=element('input',{type:'file',accept:'.json,application/json','aria-label':'Open document'});file.hidden=true;file.onchange=async()=>{try{api.Open(JSON.parse(await file.files[0].text()));}catch(e){say(e.message);}file.value='';};root.append(file);
 const actions=[['Bold',()=>editor.chain().focus().toggleBold().run()],['Italic',()=>editor.chain().focus().toggleItalic().run()],['Underline',()=>editor.chain().focus().toggleUnderline().run()],['Heading',()=>editor.chain().focus().toggleHeading({level:2}).run()],['List',()=>editor.chain().focus().toggleBulletList().run()],['Quote',()=>editor.chain().focus().toggleBlockquote().run()],['Undo',()=>editor.chain().focus().undo().run()],['Redo',()=>editor.chain().focus().redo().run()],['Insert paragraph',()=>editor.chain().focus().insertContent({type:'paragraph',content:[{type:'text',text:'New paragraph'}]}).run()],['Move up',()=>{const hit=selected();if(!hit)return;let prev;editor.state.doc.forEach((n,pos)=>{if(pos<hit.pos)prev=n;});if(prev)api.Update(hit.node.attrs.id,null,'move',prev.attrs.id);}],['Delete block',()=>{const hit=selected();if(hit)api.Update(hit.node.attrs.id,null,'remove');}],['Copy text',async()=>{await navigator.clipboard.writeText(editor.getText());say('Copied text');}],['Theme',()=>api.Theme(envelope.theme.mode==='paper'?'ink':'paper')],['Save',()=>api.Save()],['Reopen',()=>file.click()],['Export HTML',()=>api.Export()]];
 for(const [label,fn]of actions){const b=element('button',{type:'button','aria-label':label,title:label},label);b.onmousedown=e=>e.preventDefault();b.onclick=()=>Promise.resolve().then(fn).catch(e=>say(e.message));if(!envelope.editor.editable&&!['Copy text','Theme','Save','Reopen','Export HTML'].includes(label))b.disabled=true;toolbar.append(b);}
 // Summary activation commits one native attribute transaction; no DOM-observer race.
 function toggleDisclosure(e){
   const summary=e.target.closest?.('summary');
   if(!summary||!host.contains(summary))return;
   if(e.type==='keydown'&&!['Enter',' '].includes(e.key))return;
   e.preventDefault();e.stopPropagation();
   const details=summary.closest('details'),hit=locate(details.id);
   editor.view.dispatch(editor.state.tr.setNodeMarkup(hit.pos,undefined,{...hit.node.attrs,open:!hit.node.attrs.open}));
 }
 host.addEventListener('click',toggleDisclosure,true);
 host.addEventListener('keydown',toggleDisclosure,true);
 applyAppearance();renderNavigation();inspector();return api;
}
if(document.querySelector('#te-document')){try{window.TextEngine=mount(document.querySelector('#textengine'),JSON.parse(document.querySelector('#te-document').textContent));window.textengineReady=true;}catch(error){const root=document.querySelector('#textengine');root.textContent=error.message;root.setAttribute('role','alert');throw error;}}
