#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
@Time   : 2026/1/7 15:31
@Author : zhx
@File   : bailian_output_parser.py
"""
from langchain_classic.output_parsers import DatetimeOutputParser
from langchain_core.prompts import ChatPromptTemplate
from app.bailian.bailian_tools import llm, chat_prompt_template


# parser = StrOutputParser()
# parser = CommaSeparatedListOutputParser()
# parser = BooleanOutputParser()
# parser = JsonOutputParser()
parser = DatetimeOutputParser()
instructions = parser.get_format_instructions()

# chain = chat_prompt_template | llm | parser

prompt = ChatPromptTemplate.from_messages([
    ("system", f"必须按照以下格式返回日期时间：{instructions}"),
    ("human", "请将以下自然语言转换为标准日期时间格式：{text}")
])

chain = prompt | llm | parser

resp = chain.invoke({"text": "二零二五年五月一日上午十点十分"})

print(resp)
