import asyncio
import json
import os
import sys
import traceback

from tools.search_documents import run as search_documents
from tools.query_database import run as query_database
from tools.graph_lookup import run as graph_lookup

from dotenv import load_dotenv
load_dotenv(dotenv_path="../backend/.env")

# -----------------------------
# JSON-RPC helpers
# -----------------------------
def send(message):
    sys.stdout.write(json.dumps(message) + "\n")
    sys.stdout.flush()

async def read_message():
    line = await asyncio.get_event_loop().run_in_executor(None, sys.stdin.readline)
    if not line:
        return None
    return json.loads(line)

# -----------------------------
# Resources
# -----------------------------
def load_resources():
    with open("resources/resource_index.json") as f:
        return json.load(f)

def load_resource_contents(uri):
    path = uri.replace("file:///", "")
    with open(f"resources/{path}") as f:
        return {
            "uri": uri,
            "mimeType": "application/json",
            "text": f.read()
        }

# -----------------------------
# Tools
# -----------------------------
TOOLS = {
    "search_documents": search_documents,
    "query_database": query_database,
    "graph_lookup": graph_lookup,
}

# -----------------------------
# MCP Message Handler
# -----------------------------
async def handle_message(msg):
    try:
        method = msg.get("method")
        params = msg.get("params", {})
        msg_id = msg.get("id")

        # List resources
        if method == "resources/list":
            send({
                "jsonrpc": "2.0",
                "id": msg_id,
                "result": {
                    "resources": load_resources(),
                    "nextCursor": None
                }
            })
            return

        # Read resource
        if method == "resources/read":
            uri = params["uri"]
            send({
                "jsonrpc": "2.0",
                "id": msg_id,
                "result": {
                    "contents": [load_resource_contents(uri)]
                }
            })
            return

        # Call tool
        if method == "tools/call":
            tool_name = params["name"]
            args = params.get("arguments", {})
            result = await TOOLS[tool_name](args)
            send({
                "jsonrpc": "2.0",
                "id": msg_id,
                "result": {"output": result}
            })
            return

        # Unknown method
        send({
            "jsonrpc": "2.0",
            "id": msg_id,
            "error": {"code": -32601, "message": "Unknown method"}
        })

    except Exception as e:
        traceback.print_exc()
        send({
            "jsonrpc": "2.0",
            "id": msg.get("id"),
            "error": {"code": -32603, "message": str(e)}
        })

# -----------------------------
# Main Loop
# -----------------------------
async def main():
    while True:
        msg = await read_message()
        if msg is None:
            break
        await handle_message(msg)

if __name__ == "__main__":
    asyncio.run(main())
