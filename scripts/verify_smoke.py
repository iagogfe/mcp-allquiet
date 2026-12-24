"""Drive the installed `mcp-allquiet` command over stdio, as an MCP client would.

Usage: `bash scripts/verify.sh` (runs this against a freshly built wheel).
"""

import asyncio
import json
import shutil

from mcp import Client, StdioServerParameters, stdio_client

# synthetic key and a closed local port: the real API is never reached
FAKE_KEY = "aq-verify-key-0000"
FAKE_BASE_URL = "https://127.0.0.1:1"
EXPECTED_TOOLS = 11


async def call_text(
    client: Client, tool: str, args: dict[str, str]
) -> tuple[str, bool]:
    """Call a tool and return its text and error flag, e.g. `await call_text(c, "x", {})`."""
    result = await client.call_tool(tool, args)
    return result.content[0].model_dump()["text"], bool(result.is_error)


async def check_tools(client: Client) -> None:
    """Walk the discovery flow a model follows: tools, operations, one schema."""
    tools = (await client.list_tools()).tools
    assert len(tools) == EXPECTED_TOOLS, (
        f"{len(tools)} tools, expected {EXPECTED_TOOLS}"
    )
    found, _ = await call_text(client, "list_operations", {"query": "incident"})
    assert "GET /incident/search/list" in found, f"operation missing: {found[:200]}"
    args = {"method": "POST", "path": "/incident"}
    described, failed = await call_text(client, "describe_operation", args)
    assert not failed, described
    assert "title" in json.loads(described)["request_body"]["required"], described[:200]
    error, failed = await call_text(
        client, "call_read", {"path": "/incident/search/list"}
    )
    assert failed, f"expected a connection error, got {error[:200]}"
    assert FAKE_KEY not in error, "API key leaked in an error message"


async def main() -> None:
    """Start the console script and run the checks, e.g. `asyncio.run(main())`."""
    command = shutil.which("mcp-allquiet")
    assert command, "mcp-allquiet is not on PATH, run through scripts/verify.sh"
    env = {"ALLQUIET_API_KEY": FAKE_KEY, "ALLQUIET_BASE_URL": FAKE_BASE_URL}
    params = StdioServerParameters(command=command, env=env)
    async with Client(stdio_client(params)) as client:
        await check_tools(client)
    print(f"smoke ok: {EXPECTED_TOOLS} tools over stdio")


asyncio.run(main())
