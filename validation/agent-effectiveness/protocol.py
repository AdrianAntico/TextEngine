"""Small real-stdio client for experiments; records observed protocol calls."""
from pathlib import Path
import json,os,sys,time
from mcp import Client
from mcp.client.stdio import StdioServerParameters

class Protocol:
    def __init__(self, workspace):self.workspace=Path(workspace);self.sequence=0
    async def __aenter__(self):
        env=os.environ.copy();env["TEXTENGINE_WORKSPACE"]=str(self.workspace)
        self.client=Client(StdioServerParameters(command=sys.executable,args=["-m","textengine.mcp_server"],env=env,cwd=str(self.workspace)))
        await self.client.__aenter__();return self
    async def __aexit__(self,*args):return await self.client.__aexit__(*args)
    async def call(self,name,**arguments):
        start=time.perf_counter();result=await self.client.call_tool(name,arguments)
        if result.structured_content:payload=result.structured_content
        else:
            try:payload=json.loads(result.content[0].text)
            except (ValueError,IndexError):payload={"message":"; ".join(getattr(x,"text","") for x in result.content)}
        self.sequence+=1
        event={"tool":name,"arguments":arguments,"error":bool(result.is_error),"response":payload,"seconds":time.perf_counter()-start}
        with (self.workspace/"protocol.jsonl").open("a",encoding="utf8") as f:f.write(json.dumps(event,ensure_ascii=True)+"\n")
        filename=arguments.get("filename")
        if not result.is_error and name in {"create_component","update_component","save_component"} and filename and (self.workspace/filename).is_file():
            folder=self.workspace/"trace";folder.mkdir(exist_ok=True);(folder/(str(self.sequence).zfill(3)+"-"+filename)).write_bytes((self.workspace/filename).read_bytes())
        if result.is_error:raise ValueError(json.dumps(payload))
        return payload
