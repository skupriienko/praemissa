"""Fuzz tests for empty inputs, unknown DAG nodes, and MCP 4 MiB frame guard."""

from __future__ import annotations

import io
import json

from praemissa_kuleshov_logos_graph.engine import (
    analyze_kuleshov_montage,
    detect_signature_contradictions,
    lint_logos_enthymemes,
    run_praemissa_cascade,
)
from praemissa_kuleshov_logos_graph.mcp_server import MAX_MESSAGE_BYTES, serve_stdio


def test_fuzz_empty_and_unknown_inputs_never_crash() -> None:
    assert analyze_kuleshov_montage("").paragraph_count == 0
    assert detect_signature_contradictions("   ").consistent is True
    assert lint_logos_enthymemes("").enthymeme_count == 0
    res = run_praemissa_cascade({"A": {"depends_on": ["MISSING"]}}, ["UNKNOWN"])
    codes = {f.code for f in res.findings}
    assert "PRAEMISSA_UNKNOWN_DEPENDENCY" in codes
    assert "PRAEMISSA_UNKNOWN_FAILED_ROOT" in codes


def test_fuzz_mcp_4mib_guard_and_bad_json() -> None:
    oversized = "x" * (MAX_MESSAGE_BYTES + 128)
    stdin = io.StringIO(oversized + "\n{bad-json}\n[]\n")
    stdout = io.StringIO()
    assert serve_stdio(stdin=stdin, stdout=stdout) == 0
    lines = [json.loads(line) for line in stdout.getvalue().strip().splitlines()]
    assert len(lines) == 3
    assert lines[0]["error"]["code"] == -32600
    assert lines[1]["error"]["code"] == -32700
    assert lines[2]["error"]["code"] == -32600
