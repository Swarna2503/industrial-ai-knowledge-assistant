import os
import requests

async def run(args):
    endpoint = os.getenv("AZURE_SEARCH_ENDPOINT")
    key = os.getenv("AZURE_SEARCH_KEY")
    index = os.getenv("AZURE_SEARCH_INDEX")

    url = f"{endpoint}/indexes/{index}/docs/search?api-version=2023-11-01"
    payload = {"search": args["query"], "top": 5}
    headers = {"Content-Type": "application/json", "api-key": key}

    resp = requests.post(url, json=payload, headers=headers)
    resp.raise_for_status()
    data = resp.json()

    return [
        {"id": d.get("id"), "title": d.get("title"), "content": d.get("content")}
        for d in data.get("value", [])
    ]
