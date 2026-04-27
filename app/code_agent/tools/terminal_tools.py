#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
@Time   : 2026/1/16 14:52
@Author : zhx
@File   : terminal_tools.py
"""
from app.code_agent.utils.mcp import create_mcp_stdio_client


async def get_stdio_terminal_tools():
    params = {
        "command": "python",
        "args": [
            "/Users/dawn/ai-agent-test/app/code_agent/mcp/terminal_tools.py",
        ]
    }

    client, tools = await create_mcp_stdio_client("terminal_tools", params)

    return tools
