"""A small file-oriented agent interface; no resident service or remote code."""
import argparse,json,sys
from pathlib import Path
from . import Discover,Inspect,Open,Save,Export,Update
def main():
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(dest="operation",required=True)
    d=sub.add_parser("discover");d.add_argument("--operation",dest="operation_name")
    for name in ("inspect","export","update"):
        c=sub.add_parser(name);c.add_argument("document")
        if name!="inspect":c.add_argument("output")
        if name=="update":
            c.add_argument("--target",required=True)
            c.add_argument("--action",choices=["replace","before","after","remove","move"],default="replace")
            c.add_argument("--content");c.add_argument("--before")
    a=parser.parse_args()
    try:
        if a.operation=="discover":result=Discover(a.operation_name)
        elif a.operation=="inspect":result=Inspect(Open(a.document))
        elif a.operation=="export":Export(Open(a.document),a.output);result={"status":"exported","path":a.output}
        else:
            content=json.loads(Path(a.content).read_text(encoding="utf-8")) if a.content else None
            Save(Update(Open(a.document),a.target,content,a.action,a.before),a.output)
            result={"status":"updated","target":a.target,"path":a.output}
        print(json.dumps(result,ensure_ascii=True))
    except (ValueError,TypeError,OSError) as e:
        print(json.dumps({"status":"refused","message":str(e)}));return 2
    return 0
if __name__=="__main__":sys.exit(main())
