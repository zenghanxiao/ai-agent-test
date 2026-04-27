#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
@Time   : 2026/1/21 15:42
@Author : zhx
@File   : vm.py
"""
from app.code_agent.utils.mcp import create_mcp_stdio_client


async def get_stdio_vm_tools():
    params = {
        "command": "python",
        "args": [
            "/Users/dawn/ai-agent-test/app/code_agent/mcp/vm.py",
        ]
    }

    client, tools = await create_mcp_stdio_client("vm_tools", params)

    return tools