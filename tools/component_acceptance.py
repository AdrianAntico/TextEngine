"""Actual Chrome verification through the Playwright CLI, using installed exports."""
from pathlib import Path
import subprocess,json,sys,os,shutil
ROOT=Path(sys.argv[1]);PORT=sys.argv[2] if len(sys.argv)>2 else "54421"
NODE=shutil.which("node") or "node"
CLI=os.environ.get("TEXTENGINE_PWCLI")
SESSION=os.environ.get("TEXTENGINE_SESSION","textcomponents")
COMMAND=[NODE,CLI] if CLI else [shutil.which("npx") or "npx","--yes","--package","@playwright/cli","playwright-cli"]
CASES=set(filter(None,os.environ.get('TEXTENGINE_CASES','').split(',')))
def step(name,code):
    if CASES and name not in CASES:return
    r=subprocess.run([*COMMAND,"-s="+SESSION,"run-code",code],cwd=ROOT,capture_output=True,text=True,encoding="utf-8",errors="replace")
    (ROOT/(name+".log")).write_text(r.stdout+r.stderr,encoding="utf-8")
    if r.returncode or "### Error" in r.stdout:raise RuntimeError(name+"\n"+r.stdout+r.stderr)
    print(name,"PASS")
# Two languages, six independent actual components. Responsive geometry and native structured model.
step("responsive",r"""async page => {
const evidence=[];
for(const lang of ['python','r'])for(const name of ['editorial','equation','dynamic','editable','cinematic','technical']){
 await page.goto('http://127.0.0.1:PORT/'+lang+'/'+name+'.html');
 await page.waitForFunction(()=>document.querySelector('[data-te-mount]')?.textEngine);
 for(const width of [1100,390]){
 await page.setViewportSize({width,height:850});
 const result=await page.evaluate(()=>{
 const root=document.querySelector('[data-te-mount]'),api=root.textEngine;
 const d=api.Inspect().document;
 if(getComputedStyle(root).getPropertyValue('--accent').trim()==='')throw Error('Component CSS missing');
 const button=root.querySelector('button');if(button&&getComputedStyle(button).padding!=='5px 8px')throw Error('Unstyled component controls');
 if(document.documentElement.scrollWidth>innerWidth)throw Error('Horizontal page overflow');
 if(!d.content.content.length)throw Error('Missing content');
 if(document.querySelectorAll('[id]').length!==new Set([...document.querySelectorAll('[id]')].map(e=>e.id)).size)throw Error('Duplicate DOM ids');
 return {id:d.id,revision:api.Inspect().revision,width:innerWidth,height:root.getBoundingClientRect().height,math:root.querySelectorAll('.katex').length,code:root.querySelectorAll('.hljs-keyword,.hljs-string').length,content:d.content};
 });
 evidence.push({lang,name,...result});
 if(width===1100||name==='editable')await page.locator('[data-te-mount]').screenshot({path:'EVIDENCE/'+lang+'-'+name+'-'+width+'.png',animations:'disabled'});
 }
}
return evidence;
}""".replace("PORT",PORT).replace("EVIDENCE",ROOT.as_posix()))
step("independence-lifecycle",r"""async page => {
 await page.goto('http://127.0.0.1:PORT/python/gallery.html');
 await page.waitForFunction(()=>document.querySelectorAll('.textengine-component').length===6);
 return await page.evaluate(()=>{
 const roots=[...document.querySelectorAll('.textengine-component')],apis=roots.map(e=>e.textEngine),editors=apis.map(a=>a.editor),views=editors.map(e=>e.view);
 const before=apis.map(a=>a.Inspect().document),api=apis[2],value=structuredClone(before[2].content.content.find(n=>n.attrs.id==='observation'));
 value.attrs.value='422.79';value.attrs.label='2024 / NOAA GML';value.attrs.uncertainty='Supplied uncertainty: 0.09 ppm';
 api.Update('observation',value);
 const after=api.Inspect().document;
 if(after.content.content.find(n=>n.attrs.id==='observation').attrs.value!=='422.79'||!roots[2].innerText.includes('422.79'))throw Error('Read-only dynamic update missing');
 if(apis.some((a,i)=>a.editor!==editors[i]||a.editor.view!==views[i]))throw Error('Engine recreated');
 for(const i of [0,1,3,4,5])if(JSON.stringify(before[i])!==JSON.stringify(apis[i].Inspect().document))throw Error('Unrelated component changed');
 const rootStyle=structuredClone(after.style);rootStyle.show=false;api.Update(null,{StyleParams:rootStyle});if(getComputedStyle(roots[2].querySelector('.textengine-surface')).display!=='none')throw Error('Hide failed');
 rootStyle.show=true;api.Update(null,{StyleParams:rootStyle});if(getComputedStyle(roots[2].querySelector('.textengine-surface')).display==='none')throw Error('Restore failed');
 api.Open(after);
 if(JSON.stringify(after)!==JSON.stringify(api.Inspect().document))throw Error('Native reopen changed state');
 const duplicate=apis[0].Inspect().document;
 // Independent same authored identities must still have unique DOM IDs.
 const host=document.createElement('div');document.body.append(host);const extra=TextEngineRuntime.mount(host,duplicate);
 const ids=[...document.querySelectorAll('[id]')].map(e=>e.id);if(new Set(ids).size!==ids.length)throw Error('Duplicate scoped ids');
 extra.Destroy();host.remove();
 return {sameSixEditors:true,sameSixViews:true,unrelatedFiveExact:true,exactValue:'422.79',hideRestore:true,nativeReopenExact:true,duplicateAuthorIdsScoped:true};
 });
}""".replace("PORT",PORT))
step("physical-editing",r"""async page => {
 await page.goto('http://127.0.0.1:PORT/python/editable.html');
 await page.waitForFunction(()=>document.querySelector('[data-te-mount]')?.textEngine);
 const original=await page.evaluate(()=>{window.originalEditor=document.querySelector('[data-te-mount]').textEngine.editor;return originalEditor.getText();});
 await page.locator('[data-id="edit"]').click();
 await page.keyboard.press('End');await page.keyboard.type(' Native typing witness.');
 await page.waitForFunction(()=>document.querySelector('[data-te-mount]').textEngine.editor.getText().includes('Native typing witness.'));
 await page.getByRole('button',{name:'Undo',exact:true}).click();
 await page.waitForFunction(()=>!document.querySelector('[data-te-mount]').textEngine.editor.getText().includes('Native typing witness.'));
 await page.getByRole('button',{name:'Redo',exact:true}).click();
 await page.waitForFunction(()=>document.querySelector('[data-te-mount]').textEngine.editor.getText().includes('Native typing witness.'));
 await page.keyboard.press('Control+z');
 await page.locator('[data-id="edit"]').click();await page.keyboard.press('Home');await page.keyboard.press('Control+Shift+ArrowRight');
 await page.getByRole('button',{name:'Italic',exact:true}).click();
 const format=await page.evaluate(()=>document.querySelector('[data-id="edit"] em')?.textContent);
 if(!format)throw Error('Visible native formatting missing');
 if(await page.getByRole('button',{name:'Italic',exact:true}).getAttribute('aria-pressed')!=='true')throw Error('Stale toolbar state');
 const download=page.waitForEvent('download');await page.getByRole('button',{name:'Save',exact:true}).click();
 const file=await download;await file.saveAs('EVIDENCE/edited-saved.json');
 const value=await page.evaluate(()=>document.querySelector('[data-te-mount]').textEngine.Inspect().document);
 await page.locator('input[type="file"]').setInputFiles('EVIDENCE/edited-saved.json');
 const reopened=await page.evaluate(v=>{const a=document.querySelector('[data-te-mount]').textEngine;if(a.editor!==window.originalEditor)throw Error('Editor replaced');if(JSON.stringify(v)!==JSON.stringify(a.Inspect().document))throw Error('Saved edit changed');return true;},value);
 const htmlDownload=page.waitForEvent('download');await page.getByRole('button',{name:'Export HTML',exact:true}).click();await (await htmlDownload).saveAs('EVIDENCE/edited-browser-export.html');
 await page.goto('http://127.0.0.1:PORT/edited-browser-export.html');
 await page.waitForFunction(()=>document.querySelector('[data-te-mount]')?.textEngine);
 const restored=await page.evaluate(()=>document.querySelector('[data-te-mount]').textEngine.Inspect().document);
 if(JSON.stringify(restored)!==JSON.stringify(value))throw Error('Browser exported HTML changed saved state');
 return {nativeTypingUndoRedo:true,visibleItalic:format,sameEditor:true,saveReopenExact:reopened,browserExportReopenExact:true};
}""".replace("PORT",PORT).replace("EVIDENCE",ROOT.as_posix()))
step("disclosure-animation-character",r"""async page => {
 await page.goto('http://127.0.0.1:PORT/r/equation.html');
 await page.waitForFunction(()=>document.querySelector('[data-te-mount]')?.textEngine);
 await page.locator('summary').first().click();
 await page.waitForFunction(()=>document.querySelector('details[data-te-type]').open);
 await page.locator('summary').first().focus();await page.keyboard.press('Enter');
 await page.waitForFunction(()=>!document.querySelector('details[data-te-type]').open);
 await page.goto('http://127.0.0.1:PORT/python/cinematic.html');
 await page.waitForFunction(()=>document.querySelector('[data-te-mount]')?.textEngine);
 const animation=await page.evaluate(()=>{const a=document.querySelector('[data-te-mount]').textEngine;const before=a.Inspect().document;a.Animation();a.Animation('pause');const paused=document.getAnimations().some(a=>a.playState==='paused');if(JSON.stringify(before)!==JSON.stringify(a.Inspect().document))throw Error('Animation mutated data');return paused;});
 if(!animation)throw Error('No paused native animation');
 await page.emulateMedia({reducedMotion:'reduce'});
 const reduced=await page.evaluate(()=>{const a=document.querySelector('[data-te-mount]').textEngine;return a.Animation().status==='motion-disabled'&&document.getAnimations().length===0;});
 if(!reduced)throw Error('Reduced motion failed');
 await page.emulateMedia({reducedMotion:'no-preference'});
 await page.goto('http://127.0.0.1:PORT/python/single.html');await page.waitForFunction(()=>document.querySelector('[data-te-mount]')?.textEngine);
 const character=await page.evaluate(()=>{const r=document.querySelector('[data-te-mount]');return {text:r.innerText,height:r.getBoundingClientRect().height,pageTitle:document.title};});
 if(character.text!=='A'||character.height>50)throw Error('Single character became document');
 return {nativeDisclosureMouseKeyboard:true,animationPaused:animation,reducedMotion:reduced,character};
}""".replace("PORT",PORT))

step("scientific-edit-copy-rtl",r"""async page => {
 await page.bringToFront();
 await page.context().grantPermissions(['clipboard-read','clipboard-write']);
 await page.goto('http://127.0.0.1:PORT/r/equation.html');
 await page.waitForFunction(()=>document.querySelector('[data-te-mount]')?.textEngine);
 await page.locator('[data-type="block-math"]').first().click();
 await page.waitForFunction(()=>document.querySelector('.textengine-properties').open);
 await page.getByLabel('latex',{exact:true}).fill('x_{CO_2}=422.79');
 await page.getByLabel('latex',{exact:true}).press('Tab');
 await page.waitForFunction(()=>document.querySelector('[data-te-mount]').textEngine.Inspect().document.content.content.some(n=>n.attrs?.latex==='x_{CO_2}=422.79'));
 if(!(await page.locator('.katex').first().isVisible()))throw Error('Edited equation not visible');
 await page.getByRole('button',{name:'Copy text',exact:true}).click();
 await page.waitForFunction(()=>document.querySelector('.textengine-status').textContent!=='Updated latex');
 const clipStatus=await page.locator('.textengine-status').textContent();
 let clipboard;
 if(clipStatus==='Copied text'){const copied=await page.evaluate(()=>navigator.clipboard.readText());if(!copied.includes('Concentration'))throw Error('Clipboard text missing');clipboard={status:'copied'};}
 else {if(!clipStatus.includes('not focused'))throw Error('Unexpected clipboard failure: '+clipStatus);clipboard={status:'environment-refused',reason:clipStatus};}
 await page.goto('http://127.0.0.1:PORT/python/editable.html');
 await page.waitForFunction(()=>document.querySelector('[data-te-mount]')?.textEngine);
 const rtl=await page.evaluate(()=>{
 const a=document.querySelector('[data-te-mount]').textEngine,d=a.Inspect().document,t=structuredClone(d.typography);t.direction='rtl';t.font_family='Arial,sans-serif';t.FontAxisParams=[{tag:'wght',value:650}];a.Update(null,{TypographyParams:t});
 const host=document.querySelector('.tiptap').parentElement;
 if(getComputedStyle(host).direction!=='rtl'||getComputedStyle(host).fontVariationSettings!=='"wght" 650')throw Error('Typography not applied');
 if(JSON.stringify(d.content)!==JSON.stringify(a.Inspect().document.content))throw Error('Typography changed content');
 return {direction:getComputedStyle(host).direction,axes:getComputedStyle(host).fontVariationSettings};
 });
 return {physicalEquationEdit:true,clipboard,rtlAndAxes:rtl};
}""".replace("PORT",PORT))

step("complete-capabilities-and-focused-clipboard",r"""async page => {
 await page.goto('http://127.0.0.1:PORT/capabilities.html');await page.bringToFront();
 await page.waitForFunction(()=>document.querySelector('[data-te-mount]')?.textEngine);
 await page.context().grantPermissions(['clipboard-read','clipboard-write']);
 const original=await page.evaluate(()=>{const api=document.querySelector('[data-te-mount]').textEngine;window.nativeEditor=api.editor;return api.Inspect().document;});
 await page.getByRole('img',{name:'Two authored teal pixels',exact:true}).scrollIntoViewIfNeeded();await page.waitForFunction(()=>document.querySelector('img[loading="lazy"]').complete&&document.querySelector('img[loading="lazy"]').naturalWidth===2);
 for(const width of [1100,390]){
   await page.setViewportSize({width,height:900});
   const check=await page.evaluate(()=>{
     const root=document.querySelector('[data-te-mount]');
     if(document.documentElement.scrollWidth>innerWidth)throw Error('Capability overflow');
     if(root.querySelectorAll('.katex').length!==2)throw Error('Inline/block math missing');
     if(!root.querySelector('ol[type="A"][start="3"]')||!root.querySelector('ul'))throw Error('List semantics missing');
     if(!root.querySelector('hr'))throw Error('Native rule missing');
     if(!root.querySelector('blockquote')||!root.querySelector('pre .hljs-string')||!root.querySelector('sup')||!root.querySelector('sub'))throw Error('Rich content missing');
     const image=root.querySelector('img[loading="lazy"]');if(!image.complete||image.naturalWidth!==2)throw Error('Raster image missing');
     return {width:innerWidth,images:image.naturalWidth};
   });
   await page.locator('[data-te-mount]').screenshot({path:'EVIDENCE/capabilities-'+width+'.png',animations:'disabled'});
 }
 for(const [id,latex] of [['inline-equation','x^3'],['block-equation','y^3']]){
   await page.locator('[data-id="'+id+'"]').click();
   await page.waitForFunction(()=>document.querySelector('.textengine-properties').open);
   await page.getByLabel('latex',{exact:true}).fill(latex);
   await page.getByLabel('latex',{exact:true}).press('Control+Enter');
   await page.waitForFunction(({id,latex})=>{const a=document.querySelector('[data-te-mount]').textEngine;let found=false;a.editor.state.doc.descendants(n=>{if(n.attrs.id===id&&n.attrs.latex===latex)found=true;});return found;},{id,latex});
 }
 await page.locator('[data-id="inline-equation"]').focus();await page.keyboard.press('Enter');
 if(!(await page.getByLabel('latex',{exact:true}).isVisible()))throw Error('Math keyboard properties missing');
 await page.getByRole('button',{name:'Copy text',exact:true}).click();
 await page.waitForFunction(()=>document.querySelector('.textengine-status').textContent==='Copied text');
 const copied=await page.evaluate(async()=>({focused:document.hasFocus(),value:await navigator.clipboard.readText(),native:document.querySelector('[data-te-mount]').textEngine.editor.getText()}));
 if(!copied.value.includes('Exact decimal: 1.0000000000000002 m')||!copied.value.includes('Signed zero: -0')||!copied.value.includes('y^3'))throw Error('Scientific atom omitted from copy');
 if(!copied.focused||copied.value.replaceAll('\r\n','\n')!==copied.native)throw Error('Clipboard round trip mismatch');
 await page.evaluate(()=>navigator.clipboard.writeText(' Clipboard witness 1.0000000000000002 / -0'));
 await page.locator('[data-id="rich"]').click();await page.keyboard.press('End');await page.keyboard.press('Control+v');
 await page.waitForFunction(()=>document.querySelector('[data-id="rich"]').textContent.includes('Clipboard witness'));
 await page.keyboard.press('Control+z');
 await page.waitForFunction(()=>!document.querySelector('[data-id="rich"]').textContent.includes('Clipboard witness'));
 const final=await page.evaluate(()=>{const a=document.querySelector('[data-te-mount]').textEngine;
 if(a.editor!==window.nativeEditor)throw Error('Native editor replaced');
 let metrics=[];a.editor.state.doc.descendants(n=>{if(n.type.name==='metric')metrics.push(n.attrs.value);});
 if(metrics.join('|')!=='1.0000000000000002|-0')throw Error('Scientific text changed');
 return {metrics,inlineAndBlockEdited:true,sameEditor:true,focus:document.hasFocus()};
 });
 return {...final,copyExact:true,physicalPasteUndo:true};
}""".replace("PORT",PORT).replace("EVIDENCE",ROOT.as_posix()))
step("shared-host-exchange-lifecycle",r"""async page => {
 await page.goto('http://127.0.0.1:PORT/host.html');
 await page.waitForFunction(()=>document.querySelectorAll('.textengine-component').length===2&&document.querySelector('#external-table .ag-row'));
 const row=page.locator('#external-table .ag-row').first();
 await row.locator('.ag-cell').last().click();
 const result=await page.evaluate(()=>{
 const roots=[...document.querySelectorAll('.textengine-component')],apis=roots.map(r=>r.textEngine),editors=apis.map(a=>a.editor),other=apis[1].Inspect().document;
 const table=document.getElementById('external-table'),tableDOM=table.querySelector('.ag-root'),rows=table.innerText;
 const selected=table.querySelector('.ag-row[aria-selected="true"]');
 if(!selected)throw Error('Native table selection missing');
 const button=document.getElementById('host-button'),beforeStyle=getComputedStyle(button).cssText,buttonColor=getComputedStyle(button).backgroundColor;
 const textButton=roots[0].querySelector('button'),buttonStyle=getComputedStyle(textButton);
 if(buttonStyle.padding!=='5px 8px'||buttonStyle.borderTopStyle!=='solid'||buttonStyle.borderTopWidth==='0px')throw Error('External table CSS collided with text controls');
 if(document.querySelectorAll('[data-textengine-assets="runtime"]').length!==1||document.querySelectorAll('[data-textengine-assets="style"]').length!==1)throw Error('Text runtime duplicated');
 const link=roots[0].querySelector('a[href="#host-button"]');if(!link||link.target!=='_self')throw Error('Host anchor hijacked');
 const events=[];roots[0].addEventListener('textengine:change',e=>events.push({...e.detail}));
 const initial=apis[0].Inspect().document;
 apis[0].Update('inline-edit',{type:'inlineMath',attrs:{...initial.content.content[0].content[1].attrs,latex:'x^4'}});
 const afterEdit=apis[0].Inspect().document;
 const theme={...afterEdit.theme,mode:'ink'};apis[0].Update(null,{ThemeParams:theme});
 const snapshot=apis[0].Inspect().document;apis[0].Open(snapshot);
 if(events.map(e=>e.reason).join('|')!=='content|configuration|open')throw Error('Inaccurate change events: '+JSON.stringify(events));
 if(apis[0].editor!==editors[0]||apis[1].editor!==editors[1])throw Error('Text instances replaced');
 if(JSON.stringify(other)!==JSON.stringify(apis[1].Inspect().document))throw Error('Companion reset');
 if(table.querySelector('.ag-root')!==tableDOM||table.innerText!==rows||!selected.isConnected||selected.getAttribute('aria-selected')!=='true')throw Error('Table reset');
 if(buttonColor!==getComputedStyle(button).backgroundColor||buttonColor!=='rgb(210, 40, 100)'||getComputedStyle(button).padding!=='11px')throw Error('Host CSS changed');
 const host=document.createElement('div');host.className='host-owned';host.setAttribute('aria-label','Host mount');document.body.append(host);
 const extra=TextEngineRuntime.mount(host,initial);let refused=false;try{TextEngineRuntime.mount(host,initial);}catch{refused=true;}if(!refused)throw Error('Duplicate mount accepted');
 extra.Destroy();let staleRefused=false;try{extra.Theme('ink');}catch{staleRefused=true;}if(!staleRefused)throw Error('Destroyed handle still mutates root');if(host.className!=='host-owned'||host.getAttribute('aria-label')!=='Host mount'||host.childNodes.length||host.textEngine)throw Error('Destroy lost host attributes');
 const again=TextEngineRuntime.mount(host,initial);again.Destroy();host.remove();
 return {singleRuntime:true,sameTwoEditors:true,tableSelectionAndRootPreserved:true,hostCSSPreserved:true,textToolbarStylePreserved:true,events:events.map(e=>e.reason),duplicateMountRefused:true,destroyRemount:true,sharedSnapshot:snapshot};
 });
 for(const width of [1100,390]){await page.setViewportSize({width,height:900});if(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth))throw Error('Host overflow');}
 await page.screenshot({path:'EVIDENCE/shared-host-phone.png',fullPage:true,animations:'disabled'});
 const download=page.waitForEvent('download');await page.locator('.textengine-component').first().getByRole('button',{name:'Export HTML',exact:true}).click();await (await download).saveAs('EVIDENCE/shared-export.html');
 await page.goto('http://127.0.0.1:PORT/shared-export.html');await page.waitForFunction(()=>document.querySelector('[data-te-mount]')?.textEngine);
 const reopened=await page.evaluate(()=>document.querySelector('[data-te-mount]').textEngine.Inspect().document);
 if(JSON.stringify(reopened)!==JSON.stringify(result.sharedSnapshot))throw Error('Shared-assets browser export mismatch');
 delete result.sharedSnapshot;return {...result,sharedExportFreshReopen:true};
}""".replace("PORT",PORT).replace("EVIDENCE",ROOT.as_posix()))

step("import-security-fonts-and-bounded-update",r"""async page => {
 await page.goto('http://127.0.0.1:PORT/capabilities.html');
 await page.waitForFunction(()=>document.querySelector('[data-te-mount]')?.textEngine);
 const result=await page.evaluate(async()=>{
 const root=document.querySelector('[data-te-mount]'),api=root.textEngine,editor=api.editor,before=api.Inspect().document;
 for(const raw of [
   JSON.stringify(before).replace('"format":"TextEngine"','"format":"TextEngine","format":"TextEngine"'),
   JSON.stringify(before).replace('"format":"TextEngine"','"format":"TextEngine","\\u0066ormat":"TextEngine"'),
   JSON.stringify(before).replace('"style":{','"style":{"show":false,')
 ]){
 let refused=false;try{api.Open(raw);}catch(e){if(!e.message.includes('Duplicate JSON key'))throw e;refused=true;}
 if(!refused)throw Error('Duplicate JSON accepted');
 }
 if(JSON.stringify(before)!==JSON.stringify(api.Inspect().document)||api.editor!==editor)throw Error('Refused import changed state');
 const valid=JSON.stringify(before);TextEngineRuntime.parseJSON(valid);
 const rootStyle={...before.style,font_size:30};api.Update(null,{StyleParams:rootStyle});
 const styled=structuredClone(before.content.content.find(n=>n.attrs?.id==='metric'));styled.attrs.style.font_size=25;api.Update('metric',styled);
 if(getComputedStyle(editor.view.dom).fontSize!=='30px'||getComputedStyle(root.querySelector('[data-id="metric"] .metric-number')).fontSize!=='25px')throw Error('Explicit font styling ignored');
 api.Open(before);
 let font;
 try{const f=await new FontFace('HostVariable','local("Bahnschrift")').load();document.fonts.add(f);const t={...before.typography,font_family:'HostVariable',FontAxisParams:[{tag:'wght',value:650}]};api.Update(null,{TypographyParams:t});font={status:f.status,family:getComputedStyle(editor.view.dom).fontFamily,axes:getComputedStyle(editor.view.dom.parentElement).fontVariationSettings};}
 catch(e){font={status:'host-font-unavailable',reason:e.message};}
 const metric=api.Inspect().document.content.content.find(n=>n.attrs?.id==='metric'),start=performance.now();
 for(let i=0;i<25;i++){const next=structuredClone(metric);next.attrs.value=i%2?'1.0000000000000002':'-0';api.Update('metric',next);}
 api.Update('metric',metric);
 const synchronous_ms=performance.now()-start;
 await new Promise(requestAnimationFrame);
 if(api.editor!==editor||!root.querySelector('[data-id="metric"]').innerText.includes('1.0000000000000002'))throw Error('Bounded update failed');
 return {duplicateAndEscapedKeyRefusals:3,refusalPreservesModelAndEditor:true,hostFont:font,updates:26,synchronous_ms,scope:'one mounted component; native transactions and synchronous DOM work; next animation frame awaited; no cross-product or throughput claim'};
 });
 return result;
}""".replace("PORT",PORT))

step("visible-property-refusal-without-toolbar",r"""async page => {
 await page.goto('http://127.0.0.1:PORT/capabilities.html');
 await page.waitForFunction(()=>document.querySelector('[data-te-mount]')?.textEngine);
 const before=await page.evaluate(()=>{const a=document.querySelector('[data-te-mount]').textEngine,d=a.Inspect().document;window.refusalEditor=a.editor;a.Update(null,{EditorParams:{...d.editor,toolbar:false}});return a.Inspect().document;});
 await page.locator('[data-id="metric"]').click();
 await page.locator('.textengine-properties > summary').click();
 await page.getByLabel('value',{exact:true}).fill('not-a-supplied-number');
 await page.getByLabel('value',{exact:true}).press('Control+Enter');
 await page.waitForFunction(()=>document.querySelector('.textengine-status').textContent.includes('Metric'));
 if(!(await page.locator('.textengine-status').isVisible())||await page.getByLabel('value',{exact:true}).getAttribute('aria-invalid')!=='true')throw Error('Refusal feedback hidden');
 const after=await page.evaluate(()=>{const a=document.querySelector('[data-te-mount]').textEngine;if(a.editor!==window.refusalEditor)throw Error('Refusal rebuilt editor');return a.Inspect().document;});
 if(JSON.stringify(after)!==JSON.stringify(before))throw Error('Invalid property changed supplied state');
 return {refusalVisibleWithToolbarDisabled:true,fieldMarkedInvalid:true,stateUnchanged:true,sameEditor:true};
}""".replace("PORT",PORT))

step("native-rich-clipboard-style-roundtrip",r"""async page => {
 await page.goto('http://127.0.0.1:PORT/capabilities.html');await page.bringToFront();
 await page.waitForFunction(()=>document.querySelector('[data-te-mount]')?.textEngine);
 await page.context().grantPermissions(['clipboard-read','clipboard-write']);
 await page.evaluate(()=>{
 const a=document.querySelector('[data-te-mount]').textEngine,d=a.Inspect().document;
 const rich=structuredClone(d.content.content.find(n=>n.attrs?.id==='rich'));
 const style={...rich.attrs.style,color:'#bf254b',font_size:23};
 rich.content=[{type:'text',text:'Styled witness',marks:[{type:'bold'},{type:'spanStyle',attrs:{style}}]}];
 a.Update('rich',rich);let pos;a.editor.state.doc.descendants((n,p)=>{if(n.attrs.id==='rich')pos=p;});
 a.editor.view.focus();a.editor.commands.setTextSelection({from:pos+1,to:pos+15});
 });
 if(await page.evaluate(()=>getSelection()?.toString())!=='Styled witness')throw Error('Native clipboard selection not ready');
 await page.keyboard.press('Control+c');
 await page.evaluate(()=>{
 const a=document.querySelector('[data-te-mount]').textEngine;let pos;a.editor.state.doc.descendants((n,p)=>{if(n.attrs.id==='inline-parent')pos=p;});
 a.editor.commands.setTextSelection(pos+1);
 });
 await page.keyboard.press('Control+v');
 await page.waitForFunction(()=>document.querySelector('[data-id="inline-parent"]').textContent.includes('Styled witness'));
 const result=await page.evaluate(()=>{
 const a=document.querySelector('[data-te-mount]').textEngine,n=a.Inspect().document.content.content.find(n=>n.attrs?.id==='inline-parent');
 const text=n.content.find(n=>n.type==='text'&&n.text.includes('Styled witness'));
 const style=text?.marks?.find(m=>m.type==='spanStyle')?.attrs.style;
 if(style?.color!=='#bf254b'||style.font_size!==23||!text.marks.some(m=>m.type==='bold'))throw Error('Native rich paste lost typed formatting');
 const span=document.querySelector('[data-id="inline-parent"] [data-te-style]');
 if(getComputedStyle(span).color!=='rgb(191, 37, 75)'||getComputedStyle(span).fontSize!=='23px')throw Error('Pasted formatting not visible');
 return {nativeRichCopyPaste:true,bold:true,color:style.color,font_size:style.font_size,fullState:a.Inspect().document};
 });
 const dl=page.waitForEvent('download');await page.getByRole('button',{name:'Save',exact:true}).click();await (await dl).saveAs('EVIDENCE/rich-pasted.json');
 delete result.fullState;return result;
}""".replace("PORT",PORT).replace("EVIDENCE",ROOT.as_posix()))

step("fast-pointer-toolbar-selection",r"""async page => {
 await page.goto('http://127.0.0.1:PORT/python/editable.html');await page.bringToFront();
 await page.waitForFunction(()=>document.querySelector('[data-te-mount]')?.textEngine);
 await page.locator('[data-id="edit"]').click();
 await page.getByRole('button',{name:'Italic',exact:true}).click();
 await page.keyboard.type('Toolbar witness');
 await page.waitForFunction(()=>document.querySelector('[data-id="edit"]').textContent.includes('Toolbar witness'));
 const result=await page.evaluate(()=>{
 const a=document.querySelector('[data-te-mount]').textEngine;
 if(document.querySelector('[data-id="edit-title"]').textContent.includes('Toolbar witness'))throw Error('Toolbar edited old selection');
 return {fastPointerToolbarTyping:true,parent:a.editor.state.doc.resolve(a.editor.state.selection.from).parent.attrs.id,italic:!!document.querySelector('[data-id="edit"] em')};
 });
 if(!result.italic||result.parent!=='edit')throw Error('Toolbar selection/format mismatch');
 return result;
}""".replace("PORT",PORT))

step("native-composition-preservation",r"""async page => {
 await page.goto('http://127.0.0.1:PORT/python/editable.html');await page.bringToFront();
 await page.waitForFunction(()=>document.querySelector('[data-te-mount]')?.textEngine);
 await page.locator('[data-id="edit"]').click();await page.keyboard.press('End');
 const client=await page.context().newCDPSession(page);
 await client.send('Input.imeSetComposition',{text:'\u65e5\u672c',selectionStart:2,selectionEnd:2});
 await client.send('Input.insertText',{text:'\u65e5\u672c\u8a9e'});
 await page.waitForFunction(()=>document.querySelector('[data-id="edit"]').textContent.includes('\u65e5\u672c\u8a9e'));
 await page.waitForFunction(()=>!document.querySelector('[data-te-mount]').textEngine.editor.view.composing);
 const result=await page.evaluate(()=>{const a=document.querySelector('[data-te-mount]').textEngine;return {nativeCompositionCommitted:true,notLeftComposing:!a.editor.view.composing,parent:a.editor.state.doc.resolve(a.editor.state.selection.from).parent.attrs.id,text:document.querySelector('[data-id="edit"]').textContent};});
 await client.detach();if(result.parent!=='edit')throw Error('Composition changed target');
 return result;
}""".replace("PORT",PORT))
