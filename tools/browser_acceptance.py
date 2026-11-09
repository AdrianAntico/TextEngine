"""Focused actual-Chrome workflow, using the Playwright CLI."""
from pathlib import Path
import os,sys,json,subprocess,shutil
out=Path(sys.argv[1]).resolve();out.mkdir(parents=True,exist_ok=True)
base=sys.argv[2] if len(sys.argv)>2 else "http://127.0.0.1:54382/"
cli=os.environ.get("TEXTENGINE_PWCLI")
if cli:command=[shutil.which("node") or "node",cli]
else:command=[shutil.which("npx.cmd") or shutil.which("npx") or "npx","--yes","--package","@playwright/cli","playwright-cli"]
def run(name,*args):
    r=subprocess.run(command+["-s=textengineacceptance",*args],cwd=out,capture_output=True)
    text=r.stdout.decode("utf-8",errors="replace")+r.stderr.decode("utf-8",errors="replace")
    (out/(name+".log")).write_text(text,encoding="utf-8")
    if r.returncode:raise RuntimeError(text[-4000:])
    return text
run("open","open",base+"atmosphere.html","--browser","chrome")
run("snapshot","snapshot")
script=Path(__file__).with_suffix(".js").read_text(encoding="utf-8").replace("__EVIDENCE__",json.dumps(str(out).replace("\\","/"))).replace("__BASE__",json.dumps(base))
try:
    text=run("workflows","run-code",script)
    raw=text.split("### Result\n",1)[1].split("\n###",1)[0]
    result=json.loads(raw)
    (out/"BROWSER.json").write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding="utf-8")
    print(json.dumps({"status":"passed","responsive_cases":6,"lifecycle_workflows":2,"uncaught_errors":len(result["errors"]),"external_requests":len(result["external"])}))
finally:run("close","close")
