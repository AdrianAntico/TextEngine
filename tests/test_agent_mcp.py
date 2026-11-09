import asyncio,json,os,sys
from pathlib import Path
import pytest
pytest.importorskip("mcp")
from mcp import Client
from mcp.client.stdio import StdioServerParameters
from textengine.mcp_server import build_server
from textengine.agent import example
TOOLS={"discover_capabilities","get_parameters","get_example","create_component","inspect_component","update_component","validate_component","save_component","export_component","explain_error"}

def payload(result):
    assert not result.is_error,result.content
    return result.structured_content or json.loads(result.content[0].text)


def test_real_mcp_tools_and_errors(tmp_path):
    async def run():
        async with Client(build_server(tmp_path)) as c:
            tools=await c.list_tools();assert {t.name for t in tools.tools}==TOOLS
            assert "ConstructorCall" in json.dumps(next(t for t in tools.tools if t.name=="create_component").input_schema)
            assert payload(await c.call_tool("get_parameters",{"operation":"Update"}))["operation"]=="Update"
            assert payload(await c.call_tool("discover_capabilities",{"task":"supplied metric uncertainty"}))["matches"][0]["id"]=="scientific"
            first=payload(await c.call_tool("create_component",{"filename":"study.json","spec":example("scientific")}))
            bad=await c.call_tool("update_component",{"filename":"study.json","expected_digest":"stale",**example("edit")});assert bad.is_error
            readback=payload(await c.call_tool("inspect_component",{"filename":"study.json","include_document":True}))
            payload(await c.call_tool("save_component",{"filename":"copy.json","document":readback["document"]}))
            edited=payload(await c.call_tool("update_component",{"filename":"study.json","expected_digest":first["state_digest"],**example("edit")}))
            node=payload(await c.call_tool("inspect_component",{"filename":"study.json","target":"metric"}))
            assert node["matches"][0]["attrs"]["value"]=="1.0000000000000002"
            payload(await c.call_tool("export_component",{"filename":"study.json","output":"study.html","expected_digest":edited["state_digest"]}))
            assert (await c.call_tool("create_component",{"filename":"../escape.json","spec":example("scientific")})).is_error
            assert (await c.call_tool("create_component",{"filename":"bad.json","spec":{"constructor":"exec","arguments":{}}})).is_error
            assert payload(await c.call_tool("explain_error",{"message":"unrecognized fault"}))["known"] is False
    asyncio.run(run())


def test_real_stdio_and_native_browser_readback(tmp_path):
    async def run():
        env=os.environ.copy();env["TEXTENGINE_WORKSPACE"]=str(tmp_path)
        async with Client(StdioServerParameters(command=sys.executable,args=["-m","textengine.mcp_server"],env=env,cwd=str(tmp_path))) as c:
            assert {t.name for t in (await c.list_tools()).tools}==TOOLS
            doc=payload(await c.call_tool("create_component",{"filename":"native.json","spec":example("scientific")}))
            import textengine as te
            native=te.Open(tmp_path/"native.json")
            saved=payload(await c.call_tool("save_component",{"filename":"copy.json","document":native}))
            assert saved["id"]==doc["id"]
            assert len((await c.list_resources()).resources)==1
    asyncio.run(run())
