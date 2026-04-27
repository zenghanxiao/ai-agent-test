#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
@Time   : 2026/1/7 09:46
@Author : zhx
@File   : bailian_agent.py
"""
import os
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from pydantic import Field, BaseModel
from app.bailian.bailian_tools import create_calc_tools

load_dotenv()

class Output(BaseModel):
    args: str = Field(description="工具的入参")
    result: str = Field(description="计算的结果")

template = PromptTemplate.from_template("你是一位{role}专家，擅长回答{domain}领域的问题")
prompt = template.format(role="计算", domain="数学计算")

# 创建聊天模型实例
llm = ChatOpenAI(
    model="qwen-plus",
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    base_url=os.getenv("DASHSCOPE_BASE_URL")
)

# 创建agent，使用环境变量中的API密钥配置
agent = create_agent(
    tools=create_calc_tools(),
    model=llm,
    system_prompt=prompt,
    response_format=Output
)

resp = agent.invoke(
    {"messages": [{"role": "user", "content": "100+100=？"}]}
)

# 打印完整响应（可选）
# print(resp)

# 获取最后的结果Output
if "structured_response" in resp:
    output = resp["structured_response"]
    print(f"最后的结果Output:")
    print(f"  args: {output.args}")
    print(f"  result: {output.result}")
    
    # 也可以直接获取result字段
    final_result = output.result
    print(f"\n直接获取的计算结果: {final_result}")

# 如果没有结构化输出，可以从消息列表中获取最后一个AI消息
from langchain_core.messages import AIMessage
last_ai_message = next((msg for msg in reversed(resp["messages"]) if isinstance(msg, AIMessage)), None)
if last_ai_message and last_ai_message.content:
    print(f"\n最后AI消息的内容: {last_ai_message.content}")
