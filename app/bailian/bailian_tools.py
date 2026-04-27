#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
@Time   : 2026/1/6 15:52
@Author : zhx
@File   : bailian_tools.py
"""
from langchain_core.prompts import ChatPromptTemplate, ChatMessagePromptTemplate, FewShotPromptTemplate, PromptTemplate
from langchain_openai import ChatOpenAI
from pydantic import SecretStr, BaseModel, Field
from langchain_core.tools import tool

llm = ChatOpenAI(
    model="qwen-plus",
    api_key=SecretStr("sk-977569385de84e989826d1ddcad0d018"),
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
    streaming=True,
)

system_message_template = ChatMessagePromptTemplate.from_template(
    template="你是一位{role}专家，擅长回答{domain}领域的问题",
    role="system"
)

human_message_template = ChatMessagePromptTemplate.from_template(
    template="用户问题：{question}",
    role="user"
)

chat_prompt_template = ChatPromptTemplate.from_messages([
    system_message_template,
    human_message_template
])

class AddInputArgs(BaseModel):
    a: int = Field(description="first number")
    b: int = Field(description="second number")

@tool(
    description="add two numbers",
    args_schema=AddInputArgs,
)
def add(a, b):
    """add two numbers"""
    return a + b

tool_dict = {
    "add": add
}

llm_with_tools = llm.bind_tools([add])

chain = chat_prompt_template | llm_with_tools

# resp = chain.invoke(input={"role": "计算", "domain": "数学计算", "question": "使用工具计算：100 + 100 = ?"})
#
# for tool_call in resp.tool_calls:
#     args = tool_call["args"]
#     func = tool_call["name"]
#
#     tool_func = tool_dict[func]
#     tool_content = tool_func.invoke(args)
#     print(tool_content)

def create_calc_tools():
    return [add]

calc_tools = create_calc_tools()