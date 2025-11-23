import asyncio
from langchain_mcp_adapters.client import MultiServerMCPClient
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

# Task 1: provide the configuration of server to which client has to connect
# SERVERS = {
#     "transport": "stdio",
#     "Math": {
#       "command": "C:\\Users\\Akash soni\\miniconda3\\Scripts\\uvx.exe",
#       "args": [
#         "run",
#         "fastmcp",
#         "run",
#         "C:\\learning\\gen_ai\\campusx\\MCP-MATH-SERVER\\main.py",
#       ],
#     }
# }


async def main():
    # Task 2: create the client instance
    client = MultiServerMCPClient({
    "Math": {
        "command": "python",
        "args": ["main.py",
        ],
        "transport": "stdio",
    }
})

    # Task 3: fetch the tools from the server
    tools = await client.get_tools()
    print(f"Fetched tools: {tools}")


if __name__ == "__main__":
    asyncio.run(main())