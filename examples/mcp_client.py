"""Provider-independent MCP client example; requires the optional MCP dependency.

It demonstrates the tool transport that a custom LLM agent loop can use.
It does not call an LLM or authenticate to a cluster.
"""
import argparse
import asyncio
import json
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def main(server: str, run_demo: bool) -> None:
    params = StdioServerParameters(command=str(Path(server).resolve()), args=[])
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = await session.list_tools()
            names = sorted(t.name for t in tools.tools)
            expected = ["demo_plan", "demo_run", "toolkit_info"]
            if names != expected:
                raise RuntimeError(f"Unexpected tools: {names}")

            async def call(name):
                response = await session.call_tool(name, arguments={})
                if response.isError:
                    raise RuntimeError(f"{name} returned error: {response.content}")
                if response.structuredContent is not None:
                    return response.structuredContent
                return json.loads(response.content[0].text)

            info = await call("toolkit_info")
            plan = await call("demo_plan")
            assert info["live_hpc"] is False
            assert len(plan["tasks"]) == 4
            output = {"tools": names, "info": info, "planned_tasks": len(plan["tasks"])}
            if run_demo:
                result = await call("demo_run")
                assert result["validation"]["serial_reference"] == "matched"
                assert len(result["attempts"][1]["reused"]) == 2
                output["demo"] = result
            print(json.dumps(output, indent=2, sort_keys=True))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--server", required=True, help="Absolute MCP executable path")
    parser.add_argument("--run-demo", action="store_true", help="Explicitly run the local synthetic computation")
    args = parser.parse_args()
    asyncio.run(main(args.server, args.run_demo))
