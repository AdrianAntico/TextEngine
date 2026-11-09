"""Actual Chrome verification through the Playwright CLI, using installed exports."""
from pathlib import Path
import subprocess,json,sys,os,shutil
ROOT=Path(sys.argv[1]);PORT=sys.argv[2] if len(sys.argv)>2 else "54421"
NODE=shutil.which("node") or "node"
CLI=os.environ.get("TEXTENGINE_PWCLI")
COMMAND=[NODE,CLI] if CLI else [shutil.which("npx") or "npx","--yes","--package","@playwright/cli","playwright-cli"]
def step(name,code):
    r=subprocess.run([*COMMAND,"-s=textcomponents","run-code",code],cwd=ROOT,capture_output=True,text=True,encoding="utf-8",errors="replace")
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
 await page.waitForFunction(()=>document.querySelectorAll('.te-component').length===6);
 return await page.evaluate(()=>{
 const roots=[...document.querySelectorAll('.te-component')],apis=roots.map(e=>e.textEngine),editors=apis.map(a=>a.editor),views=editors.map(e=>e.view);
 const before=apis.map(a=>a.Inspect().document),api=apis[2],value=structuredClone(before[2].content.content.find(n=>n.attrs.id==='observation'));
 value.attrs.value='422.79';value.attrs.label='2024 / NOAA GML';value.attrs.uncertainty='Supplied uncertainty: 0.09 ppm';
 api.Update('observation',value);
 const after=api.Inspect().document;
 if(after.content.content.find(n=>n.attrs.id==='observation').attrs.value!=='422.79'||!roots[2].innerText.includes('422.79'))throw Error('Read-only dynamic update missing');
 if(apis.some((a,i)=>a.editor!==editors[i]||a.editor.view!==views[i]))throw Error('Engine recreated');
 for(const i of [0,1,3,4,5])if(JSON.stringify(before[i])!==JSON.stringify(apis[i].Inspect().document))throw Error('Unrelated component changed');
 const rootStyle=structuredClone(after.style);rootStyle.show=false;api.Update(null,{StyleParams:rootStyle});if(getComputedStyle(roots[2].querySelector('.te-surface')).display!=='none')throw Error('Hide failed');
 rootStyle.show=true;api.Update(null,{StyleParams:rootStyle});if(getComputedStyle(roots[2].querySelector('.te-surface')).display==='none')throw Error('Restore failed');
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
 await page.waitForFunction(()=>document.querySelector('.te-properties').open);
 await page.getByLabel('latex',{exact:true}).fill('x_{CO_2}=422.79');
 await page.getByLabel('latex',{exact:true}).press('Tab');
 await page.waitForFunction(()=>document.querySelector('[data-te-mount]').textEngine.Inspect().document.content.content.some(n=>n.attrs?.latex==='x_{CO_2}=422.79'));
 if(!(await page.locator('.katex').first().isVisible()))throw Error('Edited equation not visible');
 await page.getByRole('button',{name:'Copy text',exact:true}).click();
 await page.waitForFunction(()=>document.querySelector('.te-status').textContent!=='Updated latex');
 const clipStatus=await page.locator('.te-status').textContent();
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
