from mcp.client import Client
from mcp.transport.stdio import StdioTransport

class MCPClientWrapper:
    def __init__(self):
        self.transport = StdioTransport(
            command=["python", "server.py"],
            cwd="/Users/swarna/Desktop/industrial-ai-knowledge-assistant/mcp_server"
        )
        self.client = Client(self.transport)

    async def call_tool(self, name, args):
        async with self.client as session:
            result = await session.call_tool(name, args)
            return result.structured_content
