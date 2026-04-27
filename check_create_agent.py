#!/usr/bin/env python
# -*- coding: utf-8 -*-
from inspect import signature
from langchain.agents import create_agent

# 打印create_agent函数的签名
print("create_agent函数签名:")
print(signature(create_agent))

# 打印函数文档字符串
print("\ncreate_agent函数文档:")
print(create_agent.__doc__)
