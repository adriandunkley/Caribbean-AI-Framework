#!/usr/bin/env python3
"""Optional live-stdio smoke check using a separately installed MCP Python SDK.

Run from the repository root: python3 tools/smoke_mcp_sdk.py
The standard-library verification suite does not import or run this script.
This check does not install dependencies, modify configuration or test a native
Claude, Gemini or ChatGPT host.
"""
from __future__ import annotations

import asyncio
from importlib.metadata import version
import json
from pathlib import Path
import sys
import tempfile


async def smoke() -> dict:
    try:
        from mcp import ClientSession, StdioServerParameters
        from mcp.client.stdio import stdio_client
    except ImportError as exc:
        raise SystemExit("Optional check requires the separately installed mcp Python SDK.") from exc

    script = Path(__file__).resolve().parents[1] / "plugins/caribbean-ai-alignment/scripts/mcp_server.py"
    with tempfile.TemporaryDirectory() as directory:
        params = StdioServerParameters(command=sys.executable,
                                       args=["-u", str(script)], cwd=directory)
        async with stdio_client(params) as streams:
            async with ClientSession(*streams) as session:
                initialized = await session.initialize()
                discovered = await session.list_tools()
                result = await session.call_tool("explain_rubric", {})
                names = sorted(tool.name for tool in discovered.tools)
                content = result.structuredContent
                if initialized.protocolVersion != "2025-11-25":
                    raise RuntimeError("Unexpected negotiated protocol version")
                if names != ["assess_alignment", "explain_rubric"]:
                    raise RuntimeError("Unexpected tool list")
                if result.isError or not isinstance(content, dict) or len(content.get("domains", [])) != 8:
                    raise RuntimeError("Rubric call failed or returned an unexpected domain count")
                return {
                    "status": "PASS",
                    "sdk_version": version("mcp"),
                    "python": sys.version.split()[0],
                    "protocol": initialized.protocolVersion,
                    "server": initialized.serverInfo.name,
                    "adapter_version": initialized.serverInfo.version,
                    "tools": names,
                    "rubric_domains": len(content["domains"]),
                    "is_error": result.isError,
                    "scope": "Live stdio initialization, discovery and rubric call only; not native-host or error-path conformance.",
                }


if __name__ == "__main__":
    print(json.dumps(asyncio.run(asyncio.wait_for(smoke(), timeout=15)), indent=2))
