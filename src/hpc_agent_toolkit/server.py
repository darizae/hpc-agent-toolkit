"""Optional stdio MCP adapter. No SSH, arbitrary paths or scheduler writes."""
from . import __version__
from .demo import plan, run


def create_server():
    from mcp.server.fastmcp import FastMCP

    server = FastMCP("hpc-agent-toolkit")

    @server.tool()
    def toolkit_info() -> dict:
        """Return version, capabilities and explicit offline-only boundary."""
        return {"version": __version__, "mode": "local-preview",
                "live_hpc": False, "tools": ["toolkit_info", "demo_plan", "demo_run"]}

    @server.tool()
    def demo_plan() -> dict:
        """Return deterministic synthetic task plan without filesystem writes."""
        return plan()

    @server.tool()
    def demo_run() -> dict:
        """Run bounded synthetic demo; writes only to a new local temporary directory."""
        return run()

    return server


def main() -> None:
    create_server().run(transport="stdio")


if __name__ == "__main__":
    main()
