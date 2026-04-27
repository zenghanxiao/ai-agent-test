#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
@Time   : 2026/1/15 14:00
@Author : zhx
@File   : shell_tools.py
"""
import shlex
import subprocess

from mcp.server import FastMCP
from typing import Annotated
from pydantic import Field

mcp = FastMCP()

@mcp.tool(name="run_shell", description="Run shell command")
def run_shell_command(command: Annotated[str, Field(description="shell command will be executed", examples=["ls -al"])]) -> str:
    try:
        shell_command = shlex.split(command)
        if "rm" in shell_command:
            raise Exception("不允许使用rm")

        res = subprocess.run(command, shell=True, capture_output=True, text=True)

        if res.returncode != 0:
            return res.stderr
        return res.stdout
    except Exception as e:
        return str(e)

@mcp.tool(name="run_shell_by_popen", description="Run shell command")
def run_shell_command_by_popen(command: str):
    p = subprocess.Popen(command, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    stdout, stderr = p.communicate()
    if stderr:
        return stderr
    return stdout

if __name__ == "__main__":
    mcp.run(transport="stdio")