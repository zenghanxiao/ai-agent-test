#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
@Time   : 2026/1/16 15:22
@Author : zhx
@File   : power_shell_tools.py
"""

from app.code_agent.utils.mcp import create_mcp_stdio_client


async def get_stdio_terminal_tools():
    params = {
        "command": "python",
        "args": [
            "/Users/dawn/ai-agent-test/app/code_agent/mcp/powershell_tools.py",
        ]
    }

    client, tools = await create_mcp_stdio_client("powershell_tools", params)

    return tools