import asyncio

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

from langchain_mcp_adapters.tools import load_mcp_tools
from langchain.agents import create_agent

async def main():
    server_params = StdioServerParameters(
        command="python",
        args=["server.py"],
    )

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            tools = await load_mcp_tools(session)

            agent = create_agent("openai:gpt-4.1", tools)

            response = await agent.ainvoke({
                "messages": [{"role": "user", "content": "what's (3 + 5) x 12?"}]
            })

            print(response)

if __name__ == "__main__":
    asyncio.run(main())

