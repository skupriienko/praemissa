"""MCP 2026-07-28 stdio JSON-RPC 2.0 server for praemissa-kuleshov-logos-graph."""

from __future__ import annotations

import json
import sys
from typing import Any, TextIO

from praemissa_kuleshov_logos_graph import __version__
from praemissa_kuleshov_logos_graph.engine import (
    analyze_kuleshov_montage,
    detect_signature_contradictions,
    lint_logos_enthymemes,
    run_praemissa_cascade,
)
from praemissa_kuleshov_logos_graph.license_guard import check_license

PROTOCOL_VERSION = "2026-07-28"
MAX_MESSAGE_BYTES = 4 * 1024 * 1024  # 4 MiB guard

TOOLS: list[dict[str, Any]] = [
    {
        "name": "praemissa_cascade",
        "description": "Propagate premise-failure invalidations across a project task/assumption DAG.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "nodes": {"type": "object", "description": "Mapping of node_id -> {depends_on: [...]}."},
                "failed_roots": {"type": "array", "items": {"type": "string"}},
            },
            "required": ["nodes", "failed_roots"],
        },
    },
    {
        "name": "kuleshov_analyze_montage",
        "description": "Analyze rhetorical montage transitions, lexical overlap, and orphan jumps across paragraphs.",
        "inputSchema": {
            "type": "object",
            "properties": {"text": {"type": "string"}},
            "required": ["text"],
        },
    },
    {
        "name": "signature_detect_contradictions",
        "description": "Detect cross-paragraph polarity contradictions on shared subjects/entities.",
        "inputSchema": {
            "type": "object",
            "properties": {"text": {"type": "string"}},
            "required": ["text"],
        },
    },
    {
        "name": "logos_lint_enthymemes",
        "description": "Extract inferential connectors and flag unclosed enthymemes lacking universal warrants.",
        "inputSchema": {
            "type": "object",
            "properties": {"text": {"type": "string"}},
            "required": ["text"],
        },
    },
]


def _jsonrpc_result(req_id: Any, result: dict[str, Any]) -> dict[str, Any]:
    return {"jsonrpc": "2.0", "id": req_id, "result": result}


def _jsonrpc_error(req_id: Any, code: int, message: str) -> dict[str, Any]:
    return {"jsonrpc": "2.0", "id": req_id, "error": {"code": code, "message": message}}


def _tool_text_result(payload: dict[str, Any], *, is_error: bool = False) -> dict[str, Any]:
    return {
        "content": [{"type": "text", "text": json.dumps(payload)}],
        "isError": is_error,
    }


def _dispatch_tool(name: str, args: dict[str, Any]) -> dict[str, Any]:
    if name == "praemissa_cascade":
        nodes = dict(args.get("nodes") or {})
        failed = [str(x) for x in (args.get("failed_roots") or [])]
        res = run_praemissa_cascade(nodes, failed)
        return _tool_text_result(res.to_dict(), is_error=res.cycle_detected)

    if name == "kuleshov_analyze_montage":
        rep_m = analyze_kuleshov_montage(str(args.get("text", "")))
        return _tool_text_result(rep_m.to_dict(), is_error=False)

    if name == "signature_detect_contradictions":
        rep_c = detect_signature_contradictions(str(args.get("text", "")))
        return _tool_text_result(rep_c.to_dict(), is_error=not rep_c.consistent)

    if name == "logos_lint_enthymemes":
        rep_e = lint_logos_enthymemes(str(args.get("text", "")))
        return _tool_text_result(rep_e.to_dict(), is_error=False)

    raise KeyError(f"Unknown tool: {name}")


def handle_request(msg: dict[str, Any]) -> dict[str, Any] | None:
    """Handle a single JSON-RPC 2.0 MCP request."""
    method = msg.get("method")
    req_id = msg.get("id")

    if method == "notifications/initialized":
        return None

    if method == "initialize":
        return _jsonrpc_result(
            req_id,
            {
                "protocolVersion": PROTOCOL_VERSION,
                "capabilities": {"tools": {"listChanged": False}},
                "serverInfo": {"name": "praemissa-kuleshov-logos-graph", "version": __version__},
            },
        )

    if method == "ping":
        return _jsonrpc_result(req_id, {})

    if method == "tools/list":
        return _jsonrpc_result(req_id, {"tools": TOOLS})

    if method == "tools/call":
        lic = check_license()
        if not lic.authorized:
            return _jsonrpc_error(req_id, -32002, f"License required: {lic.reason}")

        params = msg.get("params")
        if not isinstance(params, dict):
            return _jsonrpc_error(req_id, -32602, "Invalid params: expected object.")
        tool_name = params.get("name")
        if not isinstance(tool_name, str):
            return _jsonrpc_error(req_id, -32602, "Invalid params: missing tool name.")
        arguments = params.get("arguments") or {}
        if not isinstance(arguments, dict):
            return _jsonrpc_error(req_id, -32602, "Invalid params: arguments must be an object.")
        try:
            result = _dispatch_tool(tool_name, arguments)
        except KeyError as exc:
            return _jsonrpc_error(req_id, -32601, str(exc))
        except (ValueError, TypeError) as exc:
            return _jsonrpc_error(req_id, -32602, str(exc))
        return _jsonrpc_result(req_id, result)

    return _jsonrpc_error(req_id, -32601, f"Method not found: {method}")


def serve_stdio(stdin: TextIO = sys.stdin, stdout: TextIO = sys.stdout) -> int:
    """Run the MCP stdio JSON-RPC 2.0 loop with a 4 MiB line guard."""
    for raw_line in stdin:
        if len(raw_line.encode("utf-8", errors="replace")) > MAX_MESSAGE_BYTES:
            err = _jsonrpc_error(None, -32600, f"Message exceeds {MAX_MESSAGE_BYTES} bytes limit.")
            stdout.write(json.dumps(err) + "\n")
            stdout.flush()
            continue

        stripped = raw_line.strip()
        if not stripped:
            continue

        try:
            payload = json.loads(stripped)
        except json.JSONDecodeError as exc:
            err = _jsonrpc_error(None, -32700, f"Parse error: {exc}")
            stdout.write(json.dumps(err) + "\n")
            stdout.flush()
            continue

        if not isinstance(payload, dict):
            err = _jsonrpc_error(None, -32600, "Invalid Request: expected JSON object.")
            stdout.write(json.dumps(err) + "\n")
            stdout.flush()
            continue

        response = handle_request(payload)
        if response is not None:
            stdout.write(json.dumps(response) + "\n")
            stdout.flush()

    return 0


def main() -> int:
    """Entry point for praemissa-kuleshov-logos-graph-mcp."""
    return serve_stdio()


if __name__ == "__main__":
    raise SystemExit(main())
