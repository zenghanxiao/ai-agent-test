#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
@Time   : 2026/1/7 16:31
@Author : zhx
@File   : amap_mcp_client.py
"""
import asyncio
import os
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_community.agent_toolkits import FileManagementToolkit
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain_openai import ChatOpenAI

load_dotenv()

file_toolkit = FileManagementToolkit(root_dir="/Users/dawn/ai-agent-test/.temp")
file_tools = file_toolkit.get_tools()

async def create_amap_mcp_client():
    amap_key = os.getenv("AMAP_KEY")

    mcp_config = {
        "amap": {
            "url": f"https://mcp.amap.com/sse?key={amap_key}",
            "transport": "sse",
        }
    }

    client = MultiServerMCPClient(mcp_config)

    tools = await client.get_tools()

    return client, tools

async def create_and_run_agent():
    client, tools = await create_amap_mcp_client()

    llm = ChatOpenAI(
        model="qwen-plus",
        api_key=os.getenv("DASHSCOPE_API_KEY"),
        base_url=os.getenv("DASHSCOPE_BASE_URL")
    )

    agent = create_agent(
        tools=tools + file_tools,
        model=llm,
        system_prompt="你是一个智能助手，可以调用高德 MCP 工具。"
    )

    resp = await agent.ainvoke({"messages": [{"role": "user", "content": """
##我明天计划去昆明游玩1天的旅行攻略。

#帮制作旅行攻略，考虑出行时间和路线，以及天气状况路线规划。

#制作网页地图自定义绘制旅游路线和位置。

##网页使用简约美观页面风格，景区图片以卡片展示。

#行程规划结果在高德地图app展示，并集成到h5页面中。

##同一天行程景区之间我想打车前往。

#生成文件名 kmTravel.html，保存到：/Users/dawn/ai-agent-test/.temp 目录下。
"""}]})

    # 只输出最终的回答内容
    for message in resp['messages']:
        print(message)


asyncio.run(create_and_run_agent())

