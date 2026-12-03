#!/usr/bin/env python3
"""Local, synchronous MCP adapter for Caribbean AI Alignment.

Protocol target: 2025-11-25. Transport: newline-delimited JSON-RPC over stdio.
Python 3.10+; standard library only. No network, shell, workspace discovery,
or runtime file writes. Source: https://modelcontextprotocol.io/specification/
2025-11-25/basic/transports . See ../README.md for scope and compatibility.
"""
from __future__ import annotations

import sys

# A copied plugin can be read-only. Importing its scorer must not create a
# __pycache__ directory, even when the host omits Python's -B option.
sys.dont_write_bytecode = True

import json
from typing import Any

from caribbean_alignment import (
    DOMAINS, GATES, RUBRIC_ID, ValidationError, assess_alignment,
    explain_rubric, strict_json_loads,
)

PROTOCOL_VERSION = "2025-11-25"
ADAPTER_VERSION = "0.1.1"
MAX_MESSAGE_BYTES = 2_000_000


def obj(properties: dict, required: list[str] | None = None) -> dict:
    return {"type": "object", "properties": properties,
            "required": list(properties) if required is None else required,
            "additionalProperties": False}


TEXT = {"type": "string", "minLength": 1, "maxLength": 10000}
TEXTS = {"type": "array", "items": {"type": "string", "minLength": 1,
         "maxLength": 2000}, "minItems": 1, "maxItems": 100, "uniqueItems": True}
REFS = dict(TEXTS, minItems=0)
DATE = {"type": "string", "format": "date"}
RATING = obj({"rating": {"type": ["integer", "null"], "minimum": 0,
                       "maximum": 4}, "evidence_ids": REFS, "rationale": TEXT})
GATE = obj({"status": {"enum": ["clear", "open", "unknown"]},
            "evidence_ids": REFS, "rationale": TEXT})
ASSESSMENT_SCHEMA = obj({
    "rubric_version": {"const": RUBRIC_ID},
    "project": dict(TEXT, maxLength=300), "review_date": DATE,
    "reviewer": dict(TEXT, maxLength=300),
    "context": obj({"jurisdictions": TEXTS, "communities": TEXTS,
                    "languages": TEXTS, "use_case": TEXT,
                    "decision_owner": TEXT, "scope_limitations": TEXT}),
    "evidence": {"type": "array", "maxItems": 500, "items": obj({
        "id": TEXT, "description": TEXT, "locator": TEXT, "date": DATE,
        "kind": {"enum": ["observation", "test", "document", "participant_review"]}
    })},
    "ratings": obj({key: RATING for key in DOMAINS}),
    "gates": obj({key: GATE for key in GATES}),
})
ANNOTATIONS = {"readOnlyHint": True, "destructiveHint": False,
               "idempotentHint": True, "openWorldHint": False}
TOOLS = [
    {"name": "assess_alignment", "title": "Assess Caribbean AI alignment",
     "description": "Calculate a proposed 0–100 control score from evidence-rated "
                    "domains for a declared Caribbean use case. Unknown evidence "
                    "withholds the full score. Critical concerns override status. "
                    "The software validates structure and arithmetic, not evidence truth.",
     "inputSchema": obj({"assessment": ASSESSMENT_SCHEMA}),
     "annotations": ANNOTATIONS},
    {"name": "explain_rubric", "title": "Explain the alignment rubric",
     "description": "Return domain weights, anchors, critical checks, formulae and limits.",
     "inputSchema": obj({}), "annotations": ANNOTATIONS},
]


def failure(request_id: Any, code: int, message: str) -> dict:
    response = {"jsonrpc": "2.0", "error": {"code": code, "message": message}}
    # MCP 2025-11-25 omits the ID when malformed input prevents reading one;
    # its JSONRPCErrorResponse allows an optional string/integer, never null.
    if request_id is not None:
        response["id"] = request_id
    return response


def success(request_id: Any, result: dict) -> dict:
    return {"jsonrpc": "2.0", "id": request_id, "result": result}


def tool_result(value: dict, is_error: bool = False) -> dict:
    return {"content": [{"type": "text", "text": json.dumps(
        value, ensure_ascii=False, allow_nan=False)}],
        "structuredContent": value, "isError": is_error}


class Server:
    def __init__(self) -> None:
        self.state = "new"

    def handle(self, message: Any) -> dict | None:
        if not isinstance(message, dict) or message.get("jsonrpc") != "2.0":
            return failure(None, -32600, "Expected one JSON-RPC 2.0 object")
        has_id = "id" in message
        request_id = message.get("id")
        if has_id and type(request_id) not in (str, int):
            return failure(None, -32600, "Request id must be a string or integer")
        method = message.get("method")
        if not isinstance(method, str) or not method:
            return failure(request_id, -32600, "A non-empty method is required")
        # Valid notifications never receive a JSON-RPC response.
        if not has_id:
            if method == "notifications/initialized" and self.state == "initializing":
                self.state = "ready"
            return None
        params = message.get("params", {})
        if not isinstance(params, dict):
            return failure(request_id, -32602, "params must be an object")
        if method == "ping":
            return success(request_id, {})
        if method == "initialize":
            if self.state != "new":
                return failure(request_id, -32600, "Session is already initialized")
            client = params.get("clientInfo")
            if (not isinstance(params.get("protocolVersion"), str)
                    or not params["protocolVersion"]
                    or not isinstance(params.get("capabilities"), dict)
                    or not isinstance(client, dict)
                    or not isinstance(client.get("name"), str) or not client["name"]
                    or not isinstance(client.get("version"), str) or not client["version"]):
                return failure(request_id, -32602,
                               "initialize requires protocolVersion, capabilities and clientInfo")
            self.state = "initializing"
            return success(request_id, {
                "protocolVersion": PROTOCOL_VERSION,
                "capabilities": {"tools": {"listChanged": False}},
                "serverInfo": {"name": "caribbean-ai-alignment", "version": ADAPTER_VERSION},
                "instructions": "Use supplied evidence only. This local calculator cannot "
                                "verify evidence, certify alignment or authorise deployment."
            })
        if self.state != "ready":
            return failure(request_id, -32002,
                           "Complete initialize and notifications/initialized first")
        if method == "tools/list":
            if set(params) - {"_meta"}:
                return failure(request_id, -32602, "This server has one page; no cursor is accepted")
            return success(request_id, {"tools": TOOLS})
        if method == "tools/call":
            if set(params) - {"name", "arguments", "_meta"} or not isinstance(params.get("name"), str):
                return failure(request_id, -32602, "tools/call requires a tool name and arguments object")
            name = params["name"]
            if name not in {tool["name"] for tool in TOOLS}:
                return failure(request_id, -32602, "Unknown tool")
            args = params.get("arguments", {})
            if not isinstance(args, dict):
                return failure(request_id, -32602, "arguments must be an object")
            try:
                if name == "explain_rubric":
                    if args:
                        raise ValidationError("explain_rubric takes no arguments")
                    result = explain_rubric()
                else:
                    if set(args) != {"assessment"}:
                        raise ValidationError("assess_alignment requires exactly one assessment object")
                    result = assess_alignment(args["assessment"])
                return success(request_id, tool_result(result))
            except (ValidationError, ValueError, TypeError, KeyError) as exc:
                return success(request_id, tool_result({"error": str(exc)}, True))
        return failure(request_id, -32601, "Method not found")


def emit(message: dict | None) -> None:
    if message is not None:
        # JSON escapes preserve string IDs even if a peer sends an unpaired
        # surrogate; the resulting wire bytes are always valid UTF-8.
        sys.stdout.buffer.write((json.dumps(message, ensure_ascii=True,
                                allow_nan=False, separators=(",", ":")) + "\n").encode("utf-8"))
        sys.stdout.buffer.flush()


def main() -> int:
    server = Server()
    stream = sys.stdin.buffer
    while True:
        raw = stream.readline(MAX_MESSAGE_BYTES + 1)
        if not raw:
            return 0
        if len(raw) > MAX_MESSAGE_BYTES:
            while raw and not raw.endswith(b"\n"):
                raw = stream.readline(MAX_MESSAGE_BYTES + 1)
            emit(failure(None, -32600, "Message exceeds the 2 MB limit"))
            continue
        try:
            message = strict_json_loads(raw.decode("utf-8"))
        except (ValueError, RecursionError):
            # ValueError also covers the interpreter's integer conversion
            # limit, UTF-8 decoding, JSON syntax and the strict loader checks.
            emit(failure(None, -32700, "Invalid UTF-8 JSON, duplicate key or unsupported number"))
            continue
        try:
            emit(server.handle(message))
        except (RecursionError, OverflowError):
            emit(failure(None, -32600, "Message exceeds supported nesting or numeric range"))


if __name__ == "__main__":
    raise SystemExit(main())
