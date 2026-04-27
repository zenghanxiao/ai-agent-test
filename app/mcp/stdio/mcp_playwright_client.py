#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
@Time   : 2026/1/12 14:01
@Author : zhx
@File   : mcp_playwright_client.py
"""
import asyncio
import os

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_core.messages import HumanMessage, AIMessage, ToolMessage
from langchain_mcp_adapters.tools import load_mcp_tools
from langchain_openai import ChatOpenAI
from mcp import StdioServerParameters, stdio_client, ClientSession

load_dotenv()

async def mcp_playwright_client():
    server_params = StdioServerParameters(
        command="npx",
        args=["@playwright/mcp@latest"]
    )

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            tools = await load_mcp_tools(session)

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
                system_prompt="你擅长调用本地mcp工具",
            )

            resp = await agent.ainvoke({"messages": [{"role": "user", "content": "在百度中查询北京今天的天气，读取页面信息并告诉我北京今天的温度、湿度、出行建议"}]})

            for message in resp['messages']:
                if isinstance(message, HumanMessage):
                    print("用户：", message.content)
                elif isinstance(message, AIMessage):
                    if message.content:
                        print("助理：", message.content)
                    else:
                        for tool_call in message.tool_calls:
                            print("助理【调用工具】：", tool_call["name"], tool_call["args"])
                elif isinstance(message, ToolMessage):
                    print("调用工具：", message.name)

            return resp


asyncio.run(mcp_playwright_client())

