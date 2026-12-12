import {build} from 'esbuild';
import {readFile,writeFile,copyFile,mkdir} from 'node:fs/promises';
await mkdir('build',{recursive:true});
await build({entryPoints:['js/runtime.js'],bundle:true,format:'iife',globalName:'TextEngineRuntime',outfile:'build/runtime.js',minify:true,legalComments:'eof'});
let css=await readFile('node_modules/katex/dist/katex.min.css','utf8');
const fonts=[...css.matchAll(/url\((fonts\/[^)]+)\)/g)];
for(const [full,path] of fonts){const ext=path.split('.').pop();css=css.replace(full,`url(data:font/${ext};base64,${(await readFile('node_modules/katex/dist/'+path)).toString('base64')})`);}
css+='\n'+await readFile('js/style.css','utf8');
let notices='Pinned dependencies in package-lock.json. Tiptap, ProseMirror, KaTeX and lowlight are used under MIT licenses; transitive license texts follow.\n';
// Recursively retain dependency license files without shipping comparison packages.
import {readdirSync,statSync} from 'node:fs';
function walk(dir){for(const e of readdirSync(dir)){const path=dir+'/'+e;if(e==='node_modules'&&dir!=='node_modules')continue;if(statSync(path).isDirectory())walk(path);else if(/^(license|copying)(\.|$)/i.test(e))notices+='\n--- '+path+' ---\n'+requireText(path);}}
import {readFileSync} from 'node:fs';function requireText(p){return readFileSync(p,'utf8');}walk('node_modules');
for(const dir of ['inst/assets','python/textengine/assets']){await writeFile(dir+'/style.css',css);await copyFile('build/runtime.js',dir+'/runtime.js');await copyFile('schema.json',dir+'/schema.json');await copyFile('math-fonts.json',dir+'/math-fonts.json');await writeFile(dir+'/THIRD-PARTY.txt',notices);}
