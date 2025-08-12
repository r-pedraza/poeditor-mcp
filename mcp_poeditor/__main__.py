#!/usr/bin/env python3
"""
POEditor MCP Server Entry Point

This module serves as the main entry point for the POEditor MCP server.
It initializes the server and starts listening for MCP requests.
"""

import asyncio
import sys

if __name__ == "__main__":
    try:
        from .server import main
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nShutting down POEditor MCP server...")
        sys.exit(0)
    except Exception as e:
        print(f"Error starting POEditor MCP server: {e}")
        sys.exit(1)
