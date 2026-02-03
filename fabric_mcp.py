from tools import *
from helpers.logging_config import get_logger
from helpers.utils.context import mcp, __ctx_cache
import uvicorn
import argparse
import logging



logger = get_logger(__name__)
logger.level = logging.INFO


@mcp.tool()
async def clear_context() -> str:
    """Clear the current session context.

    Returns:
        A string confirming the context has been cleared.
    """
    __ctx_cache.clear()
    return "Context cleared."


def main():
    """Main entry point for the MCP server."""
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "--transport" and len(sys.argv) > 2 and sys.argv[2] == "stdio":
        # Run with stdio transport
        mcp.run(transport="stdio")
    else:
        # Run with Streamable HTTP transport (default)
        logger.info("Starting MCP server...")
        parser = argparse.ArgumentParser(description="Run MCP Streamable HTTP based server")
        parser.add_argument("--port", type=int, default=8081, help="Localhost port to listen on")
        args = parser.parse_args()
        uvicorn.run(mcp.streamable_http_app, host="0.0.0.0", port=args.port)


if __name__ == "__main__":
    main()
