#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
@Time   : 2026/1/20 14:09
@Author : zhx
@File   : browser_tools.py
"""
from app.code_agent.utils.mcp import create_mcp_stdio_client


async def get_stdio_browser_tools():
    params = {
        "command": "python",
        "args": [
            "/Users/dawn/ai-agent-test/app/code_agent/mcp/browser_tools.py",
        ]
    }

    client, tools = await create_mcp_stdio_client("browser_tools", params)

    return tools
