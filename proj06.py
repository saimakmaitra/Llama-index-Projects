import asyncio
import sys

if sys.platform.startswith('win'):
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

import os
from dotenv import load_dotenv
from llama_index.core.agent import ReActAgent
from llama_index.llms.openai import OpenAI
from llama_index.core.tools import FunctionTool

load_dotenv()

llm = OpenAI(model="gpt-4o-mini")

def add(a: float, b: float) -> float:
    return a + b

def subtract(a: float, b: float) -> float:
    return a - b

def multiply(a: float, b: float) -> float:
    return a * b

def divide(a: float, b: float) -> float:
    return a / b

add_tool = FunctionTool.from_defaults(fn=add)
sub_tool = FunctionTool.from_defaults(fn=subtract)
mul_tool = FunctionTool.from_defaults(fn=multiply)
div_tool = FunctionTool.from_defaults(fn=divide)

agent = ReActAgent(
    tools=[add_tool, sub_tool, mul_tool, div_tool],
    llm=llm,
    verbose=True
)

async def main():
    response = await agent.run("What is 20 + (2 * 4) / (6 - 2)? Use a tool to calculate every step.")
    print(response)

if __name__ == "__main__":
    asyncio.run(main())