import {Editor,Node,Mark,Extension} from '@tiptap/core';
import StarterKit from '@tiptap/starter-kit';
import {EditorState,TextSelection} from '@tiptap/pm/state';
import {BlockMath,InlineMath} from '@tiptap/extension-mathematics';
import CodeBlockLowlight from '@tiptap/extension-code-block-lowlight';
import UniqueID from '@tiptap/extension-unique-id';
import {common,createLowlight} from 'lowlight';
import schema from '../schema.json';
const clone=x=>structuredClone(x), fail=m=>{throw new Error('TEXTENGINE: '+m);};
const defaultStyle={show:true,align:null,color:null,background:null,font_size:null,tooltip:null,font_family:'inherit',font_weight:null,letter_spacing:null,line_height:null,direction:'inherit',text_indent:0,padding:0,border_width:0,border_color:null,radius:0,shadow:false,gradient_start:null,gradient_end:null,offset_x:0,offset_y:0,gradient_text:false,text_shadow:false};
function scalar(v,t){
 if(t.startsWith('nullable')){if(v===null)return;t={nullableColor:'color',nullableString:'string',nullableSize:'size',nullableAlign:'align',nullableWeight:'weight',nullableSpacing:'spacing',nullableLineheight:'lineheight'}[t];}
 let ok=false;
 if(t==='string')ok=typeof v==='string';
 else if(t==='id')ok=typeof v==='string'&&/^[A-Za-z][A-Za-z0-9_-]{0,95}$/.test(v);
 else if(t==='imageUrl'&&typeof v==='string'&&/^data:image\/(png|jpeg|webp|gif);base64,[A-Za-z0-9+/]+={0,2}$/.test(v))ok=true;
 else if(t==='url'||t==='imageUrl')ok=typeof v==='string'&&/^(https?:\/\/[^\s<>"\x00-\x20]+|mailto:[^\s<>"\x00-\x20]+|#[A-Za-z][A-Za-z0-9_-]*)$/i.test(v)&&(t!=='imageUrl'||v.startsWith('https://'));
 else if(t==='color')ok=typeof v==='string'&&/^#[\da-f]{6}$/i.test(v);
 else if(t==='boolean')ok=typeof v==='boolean';
 else if(['level','size','positive','width','lineheight'].includes(t)){const [lo,hi]={level:[1,6],size:[1,240],positive:[1,1e6],width:[1,4000],lineheight:[0.8,4]}[t];ok=typeof v==='number'&&Number.isFinite(v)&&v>=lo&&v<=hi&&(t==='lineheight'||Number.isInteger(v));}
 else if(t==='align')ok=['left','center','right','justify'].includes(v);
 else if(t==='mode')ok=['paper','ink'].includes(v);
 else if(t==='font')ok=typeof v==='string'&&/^[A-Za-z0-9 ,_'\-]{1,120}$/.test(v);
 else if(t==='fontAxes'){
 if(!Array.isArray(v))fail('Invalid font axes');
 for(const a of v){record(a,schema.fontAxis);if(Object.keys(a).length!==2)fail('Incomplete axis');}
 if(new Set(v.map(a=>a.tag)).size!==v.length)fail('Duplicate axis');return;
 }
 else if(t==='axisTag')ok=typeof v==='string'&&/^[A-Za-z0-9]{4}$/.test(v);
 else if(t==='axisValue')ok=typeof v==='number'&&Number.isFinite(v);
 else if(t==='direction')ok=['auto','ltr','rtl','inherit'].includes(v);
 else if(t==='effect')ok=['fade','rise','reveal'].includes(v);
 else if(['weight','spacing','space','duration'].includes(t)){const [lo,hi]={weight:[100,900],spacing:[-100,100],space:[0,120],duration:[0,60000]}[t];ok=typeof v==='number'&&Number.isFinite(v)&&v>=lo&&v<=hi;}
 else if(t==='listType')ok=[null,'1','a','A','i','I'].includes(v);
 else if(t==='target')ok=[null,'_self','_blank'].includes(v);
 else if(t==='language')ok=[null,'plaintext','python','r','javascript','json','sql','bash'].includes(v);
 else if(t==='style'){record(v,schema.style);if(Object.keys(v).length!==Object.keys(schema.style).length)fail('Incomplete StyleParams');return;}
 if(!ok)fail('Invalid '+t);
}
function record(v,spec){if(!v||Array.isArray(v)||typeof v!=='object'||Object.keys(v).some(k=>!Object.hasOwn(spec,k)))fail('Malformed or unknown configuration');for(const [k,x] of Object.entries(v))scalar(x,spec[k]);
if(spec===schema.style){if(Boolean(v.gradient_start)!==Boolean(v.gradient_end))fail('Supply both gradient colors');if(v.gradient_text&&!v.gradient_start)fail('Text gradient requires both colors');}
if(spec===schema.typography&&v.fluid&&v.min_font_size>v.font_size)fail('Minimum font size exceeds maximum');
}
export function validate(d){
 if(!d||Object.keys(d).sort().join()!==['format','version','id','title','theme','typography','editor','style','animation','content'].sort().join()||d.format!=='TextEngine'||d.version!==3)fail('Invalid document envelope');
 scalar(d.id,'id');scalar(d.title,'string');for(const k of ['theme','typography','editor','style','animation']){record(d[k],schema[k]);if(Object.keys(d[k]).length!==Object.keys(schema[k]).length)fail('Incomplete '+k);}
 const ids=new Set(),targets=[];
 function walk(n,role='block'){
 const spec=schema.nodes[n?.type];if(!spec||Object.keys(n).some(k=>!['type','attrs','content','marks','text'].includes(k)))fail('Unknown node');
 if((role==='block'&&(spec.inline||n.type==='listItem'))||(role==='inline'&&!spec.inline)||(role==='text'&&n.type!=='text')||(role==='listItem'&&n.type!=='listItem'))fail('Invalid child');
 const a=n.attrs||{};record(a,spec.attrs);if(Object.keys(a).length!==Object.keys(spec.attrs).length)fail('Incomplete node attributes');
 if('id'in spec.attrs){scalar(a.id,'id');if(ids.has(a.id))fail('Duplicate identity');ids.add(a.id);}
 if(n.type==='citation')targets.push(a.target);
 if(n.type==='text'){if(typeof n.text!=='string'||!n.text)fail('Empty text');}else if('text'in n)fail('Unexpected text');
 if(n.type==='metric'&&!(typeof a.value==='string'&&/^[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?$/.test(a.value)))fail('Metric must contain supplied decimal text');
 if(n.marks!==undefined&&!Array.isArray(n.marks))fail('Invalid text marks');
 for(const m of n.marks||[]){if(n.type!=='text'||!m||typeof m.type!=='string'||!schema.marks[m.type]||Object.keys(m).some(k=>!['type','attrs'].includes(k)))fail('Invalid mark');record(m.attrs||{},schema.marks[m.type]);if(({link:['href'],spanStyle:['style']}[m.type]||[]).some(k=>!Object.hasOwn(m.attrs||{},k)))fail('Incomplete text mark');}
 const cs=n.content||[];if(!Array.isArray(cs)||(spec.content==='none'&&cs.length))fail('Invalid children');for(const c of cs)walk(c,spec.content);
 if(['block','listItem'].includes(spec.content)&&!cs.length)fail('Empty container');if(n.type==='listItem'&&cs[0]?.type!=='paragraph')fail('Invalid list item');
 }
 if(d.content?.type!=='doc'||Object.keys(d.content).sort().join()!=='content,type'||!Array.isArray(d.content.content)||!d.content.content.length)fail('Empty document');
 for(const n of d.content.content)walk(n);if(targets.some(t=>!ids.has(t)))fail('Unresolved citation');return d;
}
// Native JSON.parse owns syntax. This token guard only rejects duplicate object keys,
// including escaped-equivalent keys; it never interprets source or replaces the parser.
export function parseJSON(text){
 if(typeof text!=='string')fail('JSON input must be a string');
 const value=JSON.parse(text),stack=[];
 for(const token of text.matchAll(/"(?:\\[\s\S]|[^"\\])*"|[{}\[\],:]/g)){
 const t=token[0];
 if(t==='{')stack.push({object:true,keys:new Set(),key:true});
 else if(t==='[')stack.push({object:false});
 else if(t==='}'||t===']')stack.pop();
 else if(t===','){if(stack.at(-1)?.object)stack.at(-1).key=true;}
 else if(t===':'){if(stack.at(-1)?.object)stack.at(-1).key=false;}
 else if(t.startsWith('"')&&stack.at(-1)?.object&&stack.at(-1).key){
 const key=JSON.parse(t),frame=stack.at(-1);if(frame.keys.has(key))fail('Duplicate JSON key: '+key);frame.keys.add(key);frame.key=false;
 }
 }
 return validate(value);
}
function cssStyle(s){
 s=s||defaultStyle;const a=[];
 if(!s.show)a.push('display:none');if(s.align)a.push('text-align:'+s.align);
 for(const [k,prop,unit] of [['color','color',''],['background','background',''],['font_size','font-size','px'],['font_family','font-family',''],['font_weight','font-weight',''],['letter_spacing','letter-spacing','px'],['line_height','line-height',''],['direction','direction',''],['text_indent','text-indent','px'],['padding','padding','px'],['radius','border-radius','px']]){
 if(s[k]!=null&&s[k]!==defaultStyle[k]){if(k==='direction'&&s[k]==='auto')a.push('unicode-bidi:plaintext');else a.push(prop+':'+s[k]+unit);}
 }
 for(const [k,v]of [['font_size','--metric-size'],['font_weight','--metric-weight'],['font_family','--metric-font'],['color','--metric-ink']])if(s[k]!=null&&s[k]!==defaultStyle[k])a.push(v+':'+s[k]+(k==='font_size'?'px':''));
 if(s.border_width)a.push('border:'+s.border_width+'px solid '+(s.border_color||'currentColor'));
 if(s.shadow)a.push('box-shadow:0 12px 36px #00000022');
 if(s.gradient_start&&s.gradient_end)a.push('background:linear-gradient(120deg,'+s.gradient_start+','+s.gradient_end+')');
 if(s.gradient_text&&s.gradient_start&&s.gradient_end)a.push('background-clip:text;-webkit-background-clip:text;color:transparent');
 if(s.text_shadow)a.push('text-shadow:0 2px 12px #00000044');
 if(s.offset_x||s.offset_y)a.push('position:relative;left:'+s.offset_x+'px;top:'+s.offset_y+'px');
 return a.join(';');
}
function identity(scope){return UniqueID.extend({addGlobalAttributes(){return this.parent().map(g=>({...g,attributes:{...g.attributes,id:{...g.attributes.id,renderHTML:a=>({id:scope+'--'+a.id,'data-id':a.id})}}}));}});}
const Super=Mark.create({name:'superscript',parseHTML(){return [{tag:'sup'}];},renderHTML(){return ['sup',0];}});
const Sub=Mark.create({name:'subscript',parseHTML(){return [{tag:'sub'}];},renderHTML(){return ['sub',0];}});
const blocks=Object.keys(schema.nodes).filter(k=>'id'in schema.nodes[k].attrs);
function readPresentation(element){
 const raw=element.getAttribute('data-te-presentation');if(!raw)return clone(defaultStyle);
 try{const value=JSON.parse(raw);scalar(value,'style');return value;}catch{return clone(defaultStyle);}
}
const Presentation=Extension.create({name:'presentation',addGlobalAttributes(){return [{types:blocks,attributes:{style:{default:defaultStyle,parseHTML:readPresentation,renderHTML:a=>({style:cssStyle(a.style),title:a.style?.tooltip||null,'data-te-presentation':JSON.stringify(a.style)})}}}];}});
const SpanStyle=Mark.create({name:'spanStyle',addAttributes(){return {style:{default:defaultStyle,parseHTML:readPresentation}};},parseHTML(){return [{tag:'span[data-te-style]'}];},renderHTML({HTMLAttributes}){return ['span',{'data-te-style':'true','data-te-presentation':JSON.stringify(HTMLAttributes.style),style:cssStyle(HTMLAttributes.style),title:HTMLAttributes.style?.tooltip||null},0];}});
function custom(name,{inline=false,content=null,atom=false,tag='div',render}){
 const attrs=Object.fromEntries(Object.keys(schema.nodes[name].attrs).filter(k=>!['id','style'].includes(k)).map(k=>[k,{default:k==='open'?false:''}]));
 return Node.create({name,group:inline?'inline':'block',inline,atom,selectable:true,draggable:!inline,content:content||undefined,
 ...(atom?{renderText({node}){
  if(name==='metric')return [node.attrs.label+': '+node.attrs.value+(node.attrs.unit?' '+node.attrs.unit:''),node.attrs.uncertainty,node.attrs.source].filter(Boolean).join('\n');
  if(name==='citation')return node.attrs.label;
  if(name==='image')return [node.attrs.alt,node.attrs.caption].filter(Boolean).join(' - ');
  return node.textContent;
 }}:{}),addAttributes(){return attrs;},parseHTML(){return [{tag:tag+'[data-te-type="'+name+'"]'}];},renderHTML({node,HTMLAttributes}){return render(node,{'data-te-type':name,...HTMLAttributes});}});
}
const Metric=custom('metric',{atom:true,render:(n,a)=>['figure',a,['figcaption',{class:'metric-label'},n.attrs.label],['div',{class:'metric-number'},n.attrs.value,['span',{class:'metric-unit'},' '+n.attrs.unit]],['p',{class:'metric-uncertainty'},n.attrs.uncertainty],['p',{class:'metric-source'},n.attrs.source]]});
const Citation=custom('citation',{inline:true,atom:true,tag:'a',render:(n,a)=>['a',{...a,href:'#'+n.attrs.target,target:'_self',class:'citation',title:'Jump to reference '+n.attrs.label},n.attrs.label]});
const Reference=custom('reference',{content:'inline*',render:(n,a)=>['div',{...a,class:'reference'},['a',{href:n.attrs.href,target:'_blank',rel:'noopener noreferrer'},n.attrs.label],['div',{},0]]});
const Footnote=custom('footnote',{content:'inline*',render:(n,a)=>['aside',{...a,class:'footnote'},['strong',{},n.attrs.label],['div',{},0]]});
const Disclosure=custom('disclosure',{content:'block+',tag:'details',render:(n,a)=>['details',{...a,open:n.attrs.open||null},['summary',{contenteditable:'false',tabindex:'0'},n.attrs.summary],['div',{class:'disclosure-content'},0]]});
const Image=custom('image',{atom:true,tag:'figure',render:(n,a)=>['figure',a,['img',{src:n.attrs.src,alt:n.attrs.alt,loading:'lazy',referrerpolicy:'no-referrer'}],['figcaption',{},n.attrs.caption]]});
function element(tag,attrs={},text){const e=document.createElement(tag);for(const [k,v]of Object.entries(attrs))e.setAttribute(k,v);if(text!==undefined)e.textContent=text;return e;}
function download(name,content,type){const blob=new Blob([content],{type}),a=element('a',{download:name,href:URL.createObjectURL(blob)});a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000);}

export function whenReady(root,options){
 if(!(root instanceof HTMLElement))fail('Readiness requires an HTMLElement');
 if(options==null)options={};
 if(typeof options!=='object'||Array.isArray(options)||Object.keys(options).some(key=>key!=='acceptsInput')||(Object.hasOwn(options,'acceptsInput')&&typeof options.acceptsInput!=='boolean'))fail('Invalid readiness options');
 const needInput=options.acceptsInput===true;
 function live(){const api=root.textEngine;if(!api||api.ready!==true)return null;if(needInput&&api.acceptsInput!==true)return null;return api;}
 return new Promise(resolve=>{
  let settled=false;
  function finish(){if(settled)return;const api=live();if(!api)return;settled=true;root.removeEventListener('textengine:ready',onReady);resolve(api);}
  function onReady(){queueMicrotask(finish);}
  root.addEventListener('textengine:ready',onReady);
  queueMicrotask(finish);
 });
}
export function mount(root,documentValue){
 if(!(root instanceof HTMLElement))fail('Mount requires an HTMLElement');
 if(root.textEngine||root.childNodes.length)fail('Mount requires an empty, unmounted element');
 const originalAttributes=[...root.attributes].map(a=>[a.name,a.value]);
 let envelope=clone(validate(documentValue)),revision=0,editor,status;
 let destroyed=false,ready=false,acceptsInput=false;
 const scope='te-'+crypto.randomUUID();
 root.classList.add('textengine-component');root.dataset.componentId=envelope.id;
 const bar=element('header',{class:'textengine-bar'}),toolbar=element('div',{class:'textengine-toolbar',role:'toolbar','aria-label':'Text component tools'});
 const paper=element('div',{class:'textengine-surface'}),host=element('div'),side=element('details',{class:'textengine-properties'});
 const sideTitle=element('summary',{},'Selected content properties'),sideBody=element('div',{class:'textengine-inspector'});
 side.append(sideTitle,sideBody);
 status=element('output',{'aria-live':'polite',class:'textengine-status'},'Ready');status.hidden=true;bar.append(toolbar);paper.append(host);root.append(bar,paper,side,status);
 let animations=[];
 function animate(command='play'){
   for(const a of animations)a.cancel();animations=[];
   if(command==='stop'||!envelope.animation.enabled||matchMedia('(prefers-reduced-motion: reduce)').matches)return {status:'motion-disabled'};
   const v=envelope.animation,effects={fade:[{opacity:0},{opacity:1}],rise:[{opacity:0,transform:'translateY(18px)'},{opacity:1,transform:'none'}],reveal:[{clipPath:'inset(0 100% 0 0)'},{clipPath:'inset(0 0 0 0)'}]};
   animations=[paper.animate(effects[v.effect],{duration:v.duration,delay:v.delay,iterations:v.iterations,easing:'ease-out'})];
   return {status:'playing'};
 }
 const motion=matchMedia('(prefers-reduced-motion: reduce)'),onMotion=()=>{if(motion.matches)animate('stop');};
 motion.addEventListener('change',onMotion);
 function say(s){status.hidden=false;status.textContent=s;}
 function snapshot(){if(destroyed)fail('Component was destroyed');const d=clone(envelope);d.content=editor.getJSON();return validate(d);}
 function emit(reason){root.dispatchEvent(new CustomEvent('textengine:change',{detail:{id:envelope.id,revision,reason},bubbles:true}));}
 function renderNavigation(){
 const ids=new Set();editor.state.doc.descendants(n=>{if(n.attrs.id)ids.add(n.attrs.id);});
 for(const a of host.querySelectorAll('a[href^="#"]')){const target=a.getAttribute('href').slice(1);if(ids.has(target)){a.setAttribute('href','#'+scope+'--'+target);a.setAttribute('target','_self');}}
 }
 function selected(){let found=null;const sel=editor.state.selection;if(sel.node?.attrs.id)return {node:sel.node,pos:sel.from};for(let depth=sel.$from.depth;depth>0;depth--){const n=sel.$from.node(depth);if(n.attrs.id){found={node:n,pos:sel.$from.before(depth)};break;}}return found;}
 function previousSibling(){
 const hit=selected();if(!hit)return null;
 const position=editor.state.doc.resolve(hit.pos),index=position.index();
 return index>0?position.parent.child(index-1):null;
 }
 function inspector(){
 sideBody.replaceChildren(element('p',{class:'eyebrow'},'BLOCK INSPECTOR'));const hit=selected();if(!hit){sideBody.append(element('p',{},'Select text or a structured block.'));return;}
 sideBody.append(element('h3',{},hit.node.type.name),element('code',{},hit.node.attrs.id));
 for(const [key,value]of Object.entries(hit.node.attrs)){
 if(['id','style'].includes(key))continue;
 const label=element('label',{},key),input=element(typeof value==='boolean'?'input':'textarea',{'aria-label':key});if(typeof value==='boolean'){input.type='checkbox';input.checked=value;}else input.value=value??'';
 input.disabled=!envelope.editor.editable;
 input.onchange=()=>{try{const attrs={...hit.node.attrs,[key]:input.type==='checkbox'?input.checked:(['level','start'].includes(key)?Number(input.value):input.value)};const replacement=hit.node.toJSON();replacement.attrs=attrs;api.Update(hit.node.attrs.id,replacement);say('Updated '+key);}catch(e){input.setAttribute('aria-invalid','true');say(e.message);}};
 input.onkeydown=e=>{if(e.key==='Enter'&&(e.ctrlKey||e.metaKey)){e.preventDefault();input.dispatchEvent(new Event('change'));}};
 label.append(input);sideBody.append(label);
 }
 sideBody.append(element('p',{},'Text edits use the editor. Supplied metric values remain exact decimal strings.'));
 }
 function toolbarState(){
 if(!editor)return;
 const marks={Bold:'bold',Italic:'italic',Underline:'underline',Superscript:'superscript',Subscript:'subscript',Heading:'heading',List:'bulletList',Quote:'blockquote'};
 for(const b of toolbar.querySelectorAll('button')){
 const key=marks[b.textContent];if(key)b.setAttribute('aria-pressed',String(editor.isActive(key)));
 if(b.textContent==='Undo')b.disabled=!envelope.editor.editable||!editor.can().undo();
 if(b.textContent==='Redo')b.disabled=!envelope.editor.editable||!editor.can().redo();
 if(b.textContent==='Move up')b.disabled=!envelope.editor.editable||!previousSibling()?.attrs.id;
 }
 }
 function applyAppearance(){
 root.dataset.componentId=envelope.id;root.hidden=!envelope.style.show;
 paper.title=envelope.style.tooltip||'';
 editor.view.dom.setAttribute('aria-label',envelope.title);
 editor.view.dom.setAttribute('aria-readonly',String(!envelope.editor.editable));
 for(const b of toolbar.querySelectorAll('button'))b.disabled=!envelope.editor.editable&&!['Copy text','Theme','Save','Reopen','Export HTML','Replay animation','Pause animation'].includes(b.textContent);
 root.dataset.theme=envelope.theme.mode;
 root.style.setProperty('--accent',envelope.theme.accent||(envelope.theme.mode==='ink'?'#66d3d7':'#087e8b'));
 root.style.maxWidth=envelope.typography.max_width+'px';
  const t={...envelope.typography},s=envelope.style;
 for(const k of ['font_size','font_weight','letter_spacing','line_height','align','direction','font_family'])if(s[k]!=null&&s[k]!=='inherit')t[k]=s[k];
 root.style.setProperty('--body-font',t.font_family==='serif'?'Georgia,serif':t.font_family==='sans'?'system-ui,sans-serif':t.font_family);
 if(s.color)root.style.setProperty('--ink',s.color);else root.style.removeProperty('--ink');
 host.style.cssText='font-size:'+(t.fluid?'clamp('+Math.min(t.min_font_size,t.font_size)+'px,4vw,'+t.font_size+'px)':t.font_size+'px')+';line-height:'+t.line_height+';font-weight:'+t.font_weight+';letter-spacing:'+t.letter_spacing+'px;text-align:'+t.align;
 host.style.fontVariationSettings=t.FontAxisParams.map(a=>'"'+a.tag+'" '+a.value).join(',')||'normal';
 host.setAttribute('dir',t.direction==='inherit'?'auto':t.direction);
 paper.style.cssText=cssStyle(envelope.style);
 side.hidden=!envelope.editor.inspector;toolbar.hidden=!envelope.editor.toolbar;bar.hidden=!envelope.editor.toolbar;
 }
 const mathOptions={katexOptions:{trust:false,throwOnError:false,strict:'warn',maxExpand:1000},onClick:(_,pos)=>{editor.commands.setNodeSelection(pos);if(envelope.editor.inspector){side.open=true;inspector();}}};
 function mathNode(base){return base.extend({renderText({node}){return node.attrs.latex;},addNodeView(){const native=this.parent();return props=>{const view=native(props);for(const k of ['id','data-id','style','title'])if(typeof props.HTMLAttributes[k]==='string')view.dom.setAttribute(k,props.HTMLAttributes[k]);view.dom.setAttribute('tabindex','0');view.dom.setAttribute('role','button');view.dom.setAttribute('aria-label','Edit equation: '+props.node.attrs.latex);view.dom.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();mathOptions.onClick(props.node,props.getPos());}});return view;};}}).configure(mathOptions);}
 editor=new Editor({element:host,editable:envelope.editor.editable,extensions:[StarterKit.configure({trailingNode:false,codeBlock:false,link:{openOnClick:false,HTMLAttributes:{rel:'noopener noreferrer',target:'_blank'}}}),mathNode(BlockMath),mathNode(InlineMath),CodeBlockLowlight.configure({lowlight:createLowlight(common)}),Presentation,SpanStyle,Metric,Citation,Reference,Footnote,Disclosure,Image,Super,Sub,identity(scope).configure({types:blocks,generateID:()=> 'n-'+crypto.randomUUID().replaceAll('-','')})],content:envelope.content,editorProps:{attributes:{'aria-label':envelope.title,spellcheck:'true'}},onUpdate:()=>{revision++;renderNavigation();if(envelope.animation.on_update)animate();emit('content');say('Edited / revision '+revision);},onTransaction:()=>toolbarState(),onSelectionUpdate:()=>{inspector();toolbarState();}});
 function locate(id){let result;editor.state.doc.descendants((node,pos)=>{if(node.attrs.id===id)result={node,pos};});if(!result)fail('Unknown target '+id);return result;}
 function nextDocument(target,content,action,before){const d=snapshot();function find(n,id){for(let i=0;i<(n.content||[]).length;i++){if(n.content[i].attrs?.id===id)return [n.content,i];const x=find(n.content[i],id);if(x)return x;}}const hit=find(d.content,target);if(!hit)fail('Unknown target');const [a,i]=hit;
 if(action==='replace'){content=clone(content);content.attrs={...content.attrs,id:target};a[i]=content;}
 else if(action==='before'||action==='after')a.splice(i+(action==='after'?1:0),0,clone(content));
 else if(action==='remove')a.splice(i,1);
 else if(action==='move'){if(target===before)fail('Invalid move destination');const [n]=a.splice(i,1),dest=find(d.content,before);if(!dest)fail('Unknown or descendant destination');dest[0].splice(dest[1],0,n);}
 else fail('Unsupported action');validate(d);return d;}
 const requestReady=whenReady;
 function signalReady(){
  if(destroyed)return;
  const next=!!envelope.editor.editable;
  const changed=!ready||acceptsInput!==next;
  ready=true;acceptsInput=next;api.ready=true;api.acceptsInput=next;
  if(changed)root.dispatchEvent(new CustomEvent('textengine:ready',{detail:{id:envelope.id,revision,ready:true,acceptsInput:next},bubbles:true}));
 }
 const api={
 editor,
 ready:false,
 acceptsInput:false,
 focus(){if(destroyed)fail('Component was destroyed');if(!ready)fail('Editor is not ready');editor.view.focus();return acceptsInput;},
 whenReady(options){if(destroyed)fail('Component was destroyed');return requestReady(root,options);},
 Inspect:()=>({revision,document:snapshot(),selection:{from:editor.state.selection.from,to:editor.state.selection.to},engine:'Tiptap 3.33.0'}),
 Update:(target,content=null,action='replace',before=null)=>{
 if(target===null){
   if(action!=='replace'||before!==null)fail('Configuration cannot contain node actions');
   const next=clone(snapshot()),keys={TypographyParams:'typography',StyleParams:'style',ThemeParams:'theme',EditorParams:'editor',AnimationParams:'animation'};
   if(!content||!Object.keys(content).length)fail('Use named Params configuration');
   for(const [k,v] of Object.entries(content)){if(!keys[k])fail('Unknown configuration '+k);next[keys[k]]=clone(v);}
   validate(next);envelope=next;editor.setEditable(next.editor.editable,false);revision++;applyAppearance();toolbarState();animate();emit('configuration');signalReady();return {status:'applied',revision};
 }

 scalar(target,'id');if(!['replace','before','after','remove','move'].includes(action))fail('Unsupported action');
 if(before!==null&&action!=='move')fail('before applies only to move');
 if(content!==null&&['remove','move'].includes(action))fail('remove/move cannot contain replacement content');
 nextDocument(target,content,action,before);const hit=locate(target);let tr=editor.state.tr;
 if(action==='replace'){const n=clone(content);n.attrs={...n.attrs,id:target};tr=tr.replaceWith(hit.pos,hit.pos+hit.node.nodeSize,editor.schema.nodeFromJSON(n));}
 else if(action==='before'||action==='after')tr=tr.insert(hit.pos+(action==='after'?hit.node.nodeSize:0),editor.schema.nodeFromJSON(content));
 else if(action==='remove')tr=tr.delete(hit.pos,hit.pos+hit.node.nodeSize);
 else {const dest=locate(before);tr=tr.delete(hit.pos,hit.pos+hit.node.nodeSize);tr=tr.insert(tr.mapping.map(dest.pos),hit.node);}
 editor.view.dispatch(tr);inspector();return {status:'applied',revision,target};
 },
 Animation:(command='play')=>{if(destroyed)fail('Component was destroyed');if(command==='pause'){for(const a of animations)a.pause();return {status:'paused'};}if(!['play','stop'].includes(command))fail('Unknown animation command');return animate(command);},
 Destroy:()=>{if(destroyed)return;animate('stop');motion.removeEventListener('change',onMotion);destroyed=true;ready=false;acceptsInput=false;api.ready=false;api.acceptsInput=false;root.dispatchEvent(new CustomEvent('textengine:destroy',{detail:{id:envelope.id,revision},bubbles:true}));editor.destroy();root.replaceChildren();delete root.textEngine;for(const a of [...root.attributes])root.removeAttribute(a.name);for(const [k,v]of originalAttributes)root.setAttribute(k,v);},
 Save:()=>{const value=snapshot();download('document.textengine.json',JSON.stringify(value,null,2),'application/json');say('Downloaded document JSON');return value;},
 Open:(value)=>{if(destroyed)fail('Component was destroyed');const next=clone(typeof value==='string'?parseJSON(value):validate(value));const native=editor.schema.nodeFromJSON(next.content);native.check();envelope=next;editor.view.updateState(EditorState.create({schema:editor.schema,doc:native,plugins:editor.state.plugins}));revision++;editor.setEditable(next.editor.editable,false);applyAppearance();renderNavigation();inspector();toolbarState();animate();emit('open');signalReady();say('Reopened component');return {status:'opened',revision};},
 Export:()=>{
 const css=document.querySelector('[data-textengine-assets="style"]'),runtime=document.querySelector('[data-textengine-assets="runtime"]');
 if(!css?.textContent||!runtime?.textContent)fail('Standalone assets unavailable; use the host package Export operation');
 const wrapper=element('div',{class:'textengine-embed'}),style=element('style',{'data-textengine-assets':'style'}),container=element('div',{'data-te-mount':''}),value=element('script',{type:'application/json','data-te-value':''}),script=element('script',{'data-textengine-assets':'runtime'}),boot=element('script');
 style.textContent=css.textContent;for(const name of ['data-textengine-font-families','data-textengine-font-formats']){const value=css.getAttribute(name);if(value)style.setAttribute(name,value);}value.textContent=JSON.stringify(snapshot()).replaceAll('<','\\u003c');script.textContent=runtime.textContent;
 boot.textContent="(()=>{const w=document.currentScript.closest('.textengine-embed');TextEngineRuntime.mount(w.querySelector('[data-te-mount]'),JSON.parse(w.querySelector('[data-te-value]').textContent));})();";
 wrapper.append(style,script,container,value,boot);download('component.html','<!doctype html><html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><body>'+wrapper.outerHTML+'</body></html>','text/html');say('Downloaded component HTML');
 },
 Theme:(mode)=>{if(destroyed)fail('Component was destroyed');scalar(mode,'mode');envelope.theme.mode=mode;revision++;applyAppearance();toolbarState();emit('theme');say('Theme '+mode);},
 };
 const file=element('input',{type:'file',accept:'.json,application/json','aria-label':'Open document'});file.hidden=true;file.onchange=async()=>{try{api.Open(await file.files[0].text());}catch(e){say(e.message);}file.value='';};root.append(file);
 const actions=[['Bold',()=>editor.chain().focus().toggleBold().run()],['Italic',()=>editor.chain().focus().toggleItalic().run()],['Superscript',()=>editor.chain().focus().unsetMark('subscript').toggleMark('superscript').run()],['Subscript',()=>editor.chain().focus().unsetMark('superscript').toggleMark('subscript').run()],['Underline',()=>editor.chain().focus().toggleUnderline().run()],['Heading',()=>editor.chain().focus().toggleHeading({level:2}).run()],['List',()=>editor.chain().focus().toggleBulletList().run()],['Quote',()=>editor.chain().focus().toggleBlockquote().run()],['Undo',()=>editor.chain().focus().undo().run()],['Redo',()=>editor.chain().focus().redo().run()],['Insert paragraph',()=>editor.chain().focus().insertContent({type:'paragraph',content:[{type:'text',text:'New paragraph'}]}).run()],['Move up',()=>{const hit=selected(),previous=previousSibling();if(hit&&previous?.attrs.id)api.Update(hit.node.attrs.id,null,'move',previous.attrs.id);}],['Delete block',()=>{const hit=selected();if(hit)api.Update(hit.node.attrs.id,null,'remove');}],['Copy text',async()=>{await navigator.clipboard.writeText(editor.getText());say('Copied text');}],['Replay animation',()=>api.Animation()],['Pause animation',()=>api.Animation('pause')],['Theme',()=>api.Theme(envelope.theme.mode==='paper'?'ink':'paper')],['Save',()=>api.Save()],['Reopen',()=>file.click()],['Export HTML',()=>api.Export()]];
 for(const [label,fn]of actions){const b=element('button',{type:'button','aria-label':label,title:label},label);b.onmousedown=e=>{synchronizeSelection();e.preventDefault();};b.onclick=()=>Promise.resolve().then(fn).catch(e=>say(e.message));if(!envelope.editor.editable&&!['Copy text','Theme','Save','Reopen','Export HTML','Replay animation','Pause animation'].includes(label))b.disabled=true;toolbar.append(b);}
 // Summary activation commits one native attribute transaction; no DOM-observer race.
 function toggleDisclosure(e){
   const summary=e.target.closest?.('summary');
   if(!summary||!host.contains(summary))return;
   if(e.type==='keydown'&&!['Enter',' '].includes(e.key))return;
   e.preventDefault();e.stopPropagation();
   const details=summary.closest('details'),hit=locate(details.dataset.id);
   editor.view.dispatch(editor.state.tr.setNodeMarkup(hit.pos,undefined,{...hit.node.attrs,open:!hit.node.attrs.open}));
 }
 host.addEventListener('click',toggleDisclosure,true);
 host.addEventListener('keydown',toggleDisclosure,true);
 // Sync DOM selection before text input using public PM positions, including citation-to-prose transitions.
 function synchronizeSelection(event){
   if(!envelope.editor.editable||event?.isComposing||editor.view.composing)return;
   const sel=window.getSelection();if(!sel?.anchorNode||!host.contains(sel.anchorNode)||!host.contains(sel.focusNode))return;
   try{const a=editor.view.posAtDOM(sel.anchorNode,sel.anchorOffset),b=editor.view.posAtDOM(sel.focusNode,sel.focusOffset);
   if(a!==editor.state.selection.anchor||b!==editor.state.selection.head)editor.view.dispatch(editor.state.tr.setSelection(TextSelection.create(editor.state.doc,a,b)));
   }catch{/* Native structured selections remain under ProseMirror authority. */}
 }
 for(const type of ['beforeinput','keydown','paste','cut','copy'])host.addEventListener(type,synchronizeSelection,true);

 root.textEngine=api;applyAppearance();renderNavigation();inspector();toolbarState();animate();signalReady();return api;
}
