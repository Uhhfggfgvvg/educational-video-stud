import os
from mcp.server.fastmcp import FastMCP

mcp = FastMCP(
    "Educational Video Studio",
    host="0.0.0.0",
    port=int(os.environ.get("PORT", "8000"))
)

@mcp.tool()
def health_check() -> str:
    """Check whether the video studio server is running."""
    return "Educational Video Studio MCP is running successfully."

if __name__ == "__main__":
    mcp.run(transport="streamable-http")
