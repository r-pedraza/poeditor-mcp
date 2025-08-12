"""
POEditor MCP Server

A Model Context Protocol server for POEditor API integration.
Provides tools for managing translations, projects, and localization workflows.
"""

__version__ = "1.0.0"
__author__ = "POEditor MCP Team"
__email__ = "contact@poeditor-mcp.com"

from .server import main, server

__all__ = ["main", "server"]
