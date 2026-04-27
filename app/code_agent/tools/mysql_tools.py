#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
@Time   : 2026/1/22 10:43
@Author : zhx
@File   : mysql_tools.py
"""
from app.code_agent.utils.mcp import create_mcp_stdio_client

async def get_stdio_mysql_tools():
    params = {
        "command": "python",
        "args": [
            "/Users/dawn/ai-agent-test/app/code_agent/mcp/mysql_tools.py",
        ]
    }

    client, tools = await create_mcp_stdio_client("mysql_tools", params)

    return tools
