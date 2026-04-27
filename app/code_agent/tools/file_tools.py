#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
@Time   : 2026/1/14 14:05
@Author : zhx
@File   : file_tools.py
"""
from langchain_community.agent_toolkits import FileManagementToolkit
from langchain_community.tools import ShellTool

file_toolkit = FileManagementToolkit(root_dir="/Users/dawn/ai-agent-test/.temp")
file_tools = file_toolkit.get_tools()

shell_tools = ShellTool()