#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
@Time   : 2026/1/17 14:12
@Author : zhx
@File   : rag_tools.py
"""

from app.code_agent.utils.mcp import create_mcp_stdio_client


async def get_stdio_rag_tools():
    params = {
        "command": "python",
        "args": [
            "/Users/dawn/ai-agent-test/app/code_agent/rag/rag.py",
        ]
    }

    client, tools = await create_mcp_stdio_client("rag_tools", params)

    return tools