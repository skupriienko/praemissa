"""Integration tests for CLI commands and MCP 2026-07-28 stdio JSON-RPC 2.0 server."""

from __future__ import annotations

import io
import json
from pathlib import Path

import pytest

from praemissa_kuleshov_logos_graph import cli
from praemissa_kuleshov_logos_graph.mcp_server import PROTOCOL_VERSION, serve_stdio


def test_cli_all_subcommands(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    dag_file = tmp_path / "dag.json"
    dag_file.write_text(json.dumps({"P1": {"depends_on": []}, "T1": {"depends_on": ["P1"]}}), encoding="utf-8")

    doc_file = tmp_path / "doc.md"
    doc_file.write_text("System is fast.\n\nTherefore system scales well.", encoding="utf-8")

    assert cli.main(["healthcheck", "--json"]) == 0
    assert json.loads(capsys.readouterr().out)["status"] == "ok"

    assert cli.main(["cascade", str(dag_file), "--failed", "P1", "--json"]) == 0
    assert json.loads(capsys.readouterr().out)["invalidated_nodes"] == ["P1", "T1"]

    assert cli.main(["montage", str(doc_file), "--json"]) == 0
    assert json.loads(capsys.readouterr().out)["paragraph_count"] == 2

    assert cli.main(["contradictions", str(doc_file), "--json"]) == 0
    assert json.loads(capsys.readouterr().out)["consistent"] is True

    assert cli.main(["enthymemes", str(doc_file), "--json"]) == 0
    assert json.loads(capsys.readouterr().out)["enthymeme_count"] == 1


def test_mcp_stdio_full_session() -> None:
    requests = [
        {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": PROTOCOL_VERSION}},
        {"jsonrpc": "2.0", "method": "notifications/initialized"},
        {"jsonrpc": "2.0", "id": 2, "method": "ping"},
        {"jsonrpc": "2.0", "id": 3, "method": "tools/list"},
        {
            "jsonrpc": "2.0",
            "id": 4,
            "method": "tools/call",
            "params": {
                "name": "praemissa_cascade",
                "arguments": {
                    "nodes": {"P1": {"depends_on": []}, "T1": {"depends_on": ["P1"]}},
                    "failed_roots": ["P1"],
                },
            },
        },
        {
            "jsonrpc": "2.0",
            "id": 5,
            "method": "tools/call",
            "params": {"name": "logos_lint_enthymemes", "arguments": {"text": "A is B, therefore A is C."}},
        },
    ]
    stdin = io.StringIO("\n".join(json.dumps(r) for r in requests) + "\n")
    stdout = io.StringIO()
    assert serve_stdio(stdin=stdin, stdout=stdout) == 0

    responses = [json.loads(line) for line in stdout.getvalue().strip().splitlines()]
    assert len(responses) == 5
    assert responses[0]["result"]["protocolVersion"] == PROTOCOL_VERSION
    assert responses[1]["result"] == {}
    assert len(responses[2]["result"]["tools"]) >= 4

    cas_payload = json.loads(responses[3]["result"]["content"][0]["text"])
    assert cas_payload["invalidated_nodes"] == ["P1", "T1"]

    log_payload = json.loads(responses[4]["result"]["content"][0]["text"])
    assert log_payload["enthymeme_count"] == 1
