#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
@Time   : 2026/1/13 14:25
@Author : zhx
@File   : multi_chat.py
"""
import uuid

from langchain_community.agent_toolkits import FileManagementToolkit
from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.output_parsers import StrOutputParser
from langchain_community.chat_message_histories import ChatMessageHistory, FileChatMessageHistory
from langchain_core.runnables import RunnableWithMessageHistory

from app.code_agent.model.qwen import llm_qwen
from app.code_agent.prompts.multi_chat_prompts import multi_chat_prompt


def get_session_history(session_id: str):
    return FileChatMessageHistory(f"{session_id}.json")

file_toolkit = FileManagementToolkit(root_dir="/.temp")
file_tools = file_toolkit.get_tools()

llm_with_tools = llm_qwen.bind_tools(tools=file_tools)

chain = multi_chat_prompt | llm_with_tools | StrOutputParser()

chain_with_history = RunnableWithMessageHistory(
    runnable=chain,
    get_session_history=get_session_history,
    input_messages_key="question",
    history_messages_key="chat_history",
)

chat_session_id = uuid.uuid4()
while True:
    user_input = input("用户：")
    if user_input.lower() == "exit" or user_input.lower() == "quit":
        break

    response = chain_with_history.stream(
        {"question": user_input},
        config={"configurable": {"session_id": chat_session_id}},
    )

    print("助理：", end="")
    for chunk in response:
        print(chunk, end="")
    print("\n")

# chat_history = ChatMessageHistory(messages=[HumanMessage(content="我叫Dawn")])

# chat_history.add_user_message(HumanMessage(content="我们要做编程智能体项目"))
# chat_history.add_ai_message(AIMessage(content="好的，你想从那部分开始呢？"))

# for chunk in chain.stream({"question": "我叫什么", "chat_history": chat_history.messages}):
#     print(chunk, end="")