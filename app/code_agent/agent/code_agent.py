#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
@Time   : 2026/1/15 15:23
@Author : zhx
@File   : code_agent.py
"""
import asyncio
import time

from langchain_core.messages import AIMessage, ToolMessage
from langchain_core.prompts import PromptTemplate

from app.code_agent.tools.browser_tools import get_stdio_browser_tools
from app.code_agent.tools.file_saver import FileSaver
from app.code_agent.tools.mysql_tools import get_stdio_mysql_tools
from app.code_agent.tools.rag_tools import get_stdio_rag_tools
from app.code_agent.tools.shell_tools import get_stdio_shell_tools
from langchain.agents import create_agent
from langchain_core.runnables import RunnableConfig
from app.code_agent.model.qwen import llm_qwen
from app.code_agent.tools.file_tools import file_tools
from app.code_agent.tools.terminal_tools import get_stdio_terminal_tools
from app.code_agent.tools.vm import get_stdio_vm_tools


def format_debug_output(step_name: str, content: str, is_tool_call = False) -> None:
    if is_tool_call:
        print(f'🔄 【工具调用】 {step_name}')
        print(content.strip())
    else:
        print(f"💭 【{step_name}】")
        print(content.strip())

async def run_agent():
    memory = FileSaver()
    # shell_tools = await get_stdio_shell_tools()
    terminal_tools = await get_stdio_terminal_tools()
    rag_tools = await get_stdio_rag_tools()
    browser_tools = await get_stdio_browser_tools()
    vm_tools = await get_stdio_vm_tools()
    mysql_tools = await get_stdio_mysql_tools()

    tools = file_tools + terminal_tools + rag_tools + browser_tools + vm_tools + mysql_tools

    prompt = PromptTemplate.from_template(template="""# 角色
    你是一名优秀的工程师，你的名字叫做{name}""")

    agent = create_agent(
        tools=tools,
        model=llm_qwen,
        system_prompt=prompt.format(name="Bot"),
        checkpointer=memory,
        debug=False,
    )

    config = RunnableConfig(configurable={"thread_id": 3}, recursion_limit=100)

    while True:
        user_input= input("用户：")

        if user_input.lower() == "exit":
            break

        print("\n🤖 助手正在思考...")

        user_prompt = f"""# 要求
执行任务之前先使用 query_rag 工具查询知识库，根据知识库中的知识执行任务

# 用户问题
{user_input}"""

        iteration_count = 0
        start_time = time.time()
        last_tool_time = start_time

        async for chunk in agent.astream({"messages": [{"role": "user", "content": user_prompt}]}, config=config):
            iteration_count += 1

            print(f"\n📊 第 {iteration_count} 步执行：")

            items = chunk.items()

            for node_name, node_output in items:
                if "messages" in node_output:
                    for message in node_output["messages"]:
                        if isinstance(message, AIMessage):
                            if message.content:
                                format_debug_output("AI思考", message.content)
                            else:
                                for tool in message.tool_calls:
                                    format_debug_output("工具调用", f"{tool['name']}: {tool['args']}")
                        elif isinstance(message, ToolMessage):
                            tool_name = getattr(message, "name", "unknown")
                            tool_content = message.content

                            current_time = time.time()
                            tool_duration = current_time - last_tool_time
                            last_tool_time = current_time

                            tool_result = f"""🔧 工具：{tool_name}
📤 结果：
{tool_content}
✅ 状态：执行完成，可以开始下一个任务
️⏱️ 执行时间：{tool_duration:.2f}秒"""

                            format_debug_output("工具执行结果", tool_result, is_tool_call=True)

                        else:
                            format_debug_output("未实现", f"暂未实现的打印内容: {chunk}")

                        print()





asyncio.run(run_agent())