#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
@Time   : 2026/1/14 14:01
@Author : zhx
@File   : agent_chat.py
"""
from langchain.agents import create_agent
from langchain_core.runnables import RunnableConfig
from langgraph.checkpoint.memory import MemorySaver
from langgraph.checkpoint.mongodb import MongoDBSaver
from langgraph.checkpoint.redis import RedisSaver

from app.code_agent.model.qwen import llm_qwen
from app.code_agent.tools.file_tools import file_tools

def run_agent():
    # memory = MemorySaver()

    # with RedisSaver.from_conn_string("redis://localhost:6379") as memory:
    #     memory.setup()

    with MongoDBSaver.from_conn_string("mongodb://localhost:27017", "chat") as memory:

        agent = create_agent(
            tools=file_tools,
            model=llm_qwen,
            system_prompt="你是一个智能助手",
            checkpointer=memory,
            debug=True
        )

        config = RunnableConfig(configurable={"thread_id": 1})

        res = agent.invoke({"messages": [{"role": "user", "content": "你好，我是dawn"}]}, config=config)

        print("=" * 60)
        print(res)
        print("=" * 60)

        res = agent.invoke({"messages": [{"role": "user", "content": "我是谁?"}]}, config=config)

        print("=" * 60)
        print(res)
        print("=" * 60)

        memory.close()


if __name__ == "__main__":
    run_agent()