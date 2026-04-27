#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
@Time   : 2026/1/8 15:23
@Author : zhx
@File   : mcp_stdio_client.py
"""
import asyncio
import os
import functools

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from mcp import StdioServerParameters, ClientSession
from mcp.client.stdio import stdio_client
from langchain_mcp_adapters.tools import load_mcp_tools

load_dotenv()

async def create_mcp_stdio_client():
    server_params = StdioServerParameters(
        command="python",
        args=["/Users/dawn/ai-agent-test/app/mcp/stdio/mcp_stdio_server.py"],
    )

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            tools = await load_mcp_tools(session)
            print(tools)

            # 修复工具的参数类型问题
            def create_fixed_call(original_call):
                async def fixed_call(runtime=None, **kwargs):
                    # 移除错误的类型注解影响
                    return await original_call(runtime=runtime, **kwargs)
                return fixed_call

            for tool in tools:
                if hasattr(tool, 'coroutine') and tool.coroutine:
                    tool.coroutine = create_fixed_call(tool.coroutine)

            llm = ChatOpenAI(
                model="qwen-plus",
                api_key=os.getenv("DASHSCOPE_API_KEY"),
                base_url=os.getenv("DASHSCOPE_BASE_URL")
            )

            agent = create_agent(
                tools=tools,
                model=llm,
                system_prompt="你擅长调用本地mcp工具做计算",
            )

            resp = await agent.ainvoke({"messages": [{"role": "user", "content": "1 + 2 * 5 = ？"}]})

            print(resp)

            return resp


asyncio.run(create_mcp_stdio_client())