#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
@Time   : 2026/1/13 14:15
@Author : zhx
@File   : model.py
"""
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

llm_qwen = ChatOpenAI(
    model="qwen-plus",
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    base_url=os.getenv("DASHSCOPE_BASE_URL"),
    streaming=True
)