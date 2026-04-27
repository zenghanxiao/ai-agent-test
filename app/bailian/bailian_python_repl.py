#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
@Time   : 2026/1/7 14:54
@Author : zhx
@File   : bailian_python_repl.py
"""
import os
from langchain.agents import create_agent
from langchain_core.prompts import PromptTemplate
from langchain_experimental.tools.python.tool import PythonREPLTool

# 设置环境变量来配置API密钥
os.environ["OPENAI_API_KEY"] = "sk-977569385de84e989826d1ddcad0d018"
os.environ["OPENAI_BASE_URL"] = "https://dashscope.aliyuncs.com/compatible-mode/v1"

tools = [PythonREPLTool()]
tool_names = ["PythonREPLTool"]

# 创建系统提示词模板
system_prompt_template = PromptTemplate.from_template(template="""
你是一位专业的助手，能够执行用户的命令和回答问题。你可以使用以下工具：[{tool_names}]

工具使用注意事项：
- PythonREPLTool工具的入参是完整的python代码，不需要添加 ```py 标记
- 执行文件操作前，请确保目录存在
""")

# 生成系统提示词
system_prompt = system_prompt_template.format(
    tool_names=", ".join(tool_names)
)

# 用户输入
user_input="""
1. 向 /Users/dawn/ai-agent-test/.temp 目录下写入一个新文件，名称为：index.html
2. 写一个在线教育产品的官网，包含3个tab，分别是：首页、实战课、体系课和关于我们
3. 首页展示3个模块，分别是：热门课程、上新课程、爆款课程
4. 关于我们展示平台的联系方式等基本信息
"""

agent = create_agent(
    tools=tools,
    model="openai:qwen-plus",
    system_prompt=system_prompt
)

# 确保目标目录存在
target_dir = "/Users/dawn/ai-agent-test/.temp"
if not os.path.exists(target_dir):
    os.makedirs(target_dir)
    print(f"已创建目录: {target_dir}")
else:
    print(f"目录已存在: {target_dir}")

# 调用agent
resp = agent.invoke(
    {"messages": [{"role": "user", "content": user_input}]}
)

# 打印响应结果
print("\n=== Agent执行结果 ===")
print(resp)