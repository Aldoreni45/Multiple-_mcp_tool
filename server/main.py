from mcp.server.fastmcp import FastMCP
from tools import register_all_tools

mcp = FastMCP("all_mcp_tools")

register_all_tools(mcp)

if __name__ == "__main__":
    mcp.run()
