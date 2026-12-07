# Praemissa Kuleshov Logos Graph

4-pillar reasoning and rhetoric engine: assumption-DAG cascade, Kuleshov montage analyzer, contradiction detector, and enthymeme linter.

[![CI](https://github.com/skupriienko/praemissa-kuleshov-logos-graph/actions/workflows/ci.yml/badge.svg)](https://github.com/skupriienko/praemissa-kuleshov-logos-graph/actions/workflows/ci.yml) [![Python 3.11+](https://img.shields.io/badge/python-3.11+-3776AB.svg?logo=python&logoColor=white)](https://www.python.org/) [![Zero Dependencies](https://img.shields.io/badge/dependencies-0%20runtime-2ea44f.svg)](pyproject.toml) [![MCP 2026-07-28](https://img.shields.io/badge/MCP-2026--07--28-6f42c1.svg)](https://modelcontextprotocol.io/) [![License](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](LICENSE) [![Try Live](https://img.shields.io/badge/Try%20Live-skupriienko.github.io%2F%23ai--lab-ff69b4.svg)](https://skupriienko.github.io/#ai-lab)

## Why It Exists & First-Principles Architecture

Strategic memos, architecture RFCs, and persuasive essays often collapse when a single root assumption fails or when adjacent sections imply unstated contradictions. `praemissa-kuleshov-logos-graph` traces assumption-DAG invalidation cascades, analyzes narrative transition framing (Kuleshov Montage), detects internal contradictions, and lints missing logical premises (enthymemes).

| Module | Responsibility |
| :--- | :--- |
| `engine.py` | 4-pillar reasoning & rhetoric engine (Praemissa DAG, Kuleshov Montage, Signature, Logos Linter) |
| `models.py` | Typed reports (`CascadeResult`, `MontageReport`, `ContradictionReport`, `EnthymemeReport`, `Finding`) |
| `cli.py` | CLI with `cascade`, `montage`, `contradictions`, `enthymemes`, and `healthcheck` subcommands |
| `mcp_server.py` | Stdio JSON-RPC 2.0 MCP server (`2026-07-28`) |
| `license_guard.py` | Open-core license guard |

## Installation

```bash
pip install "git+https://github.com/skupriienko/praemissa-kuleshov-logos-graph.git"
```

## CLI Quickstart

```bash
python -m praemissa_kuleshov_logos_graph.cli cascade dag.json --failed root_assumption --json
python -m praemissa_kuleshov_logos_graph.cli healthcheck --json
```

## Python API Quickstart

```python
from praemissa_kuleshov_logos_graph import (
    analyze_kuleshov_montage,
    detect_signature_contradictions,
)

montage = analyze_kuleshov_montage("Problem statement.\n\nProposed architecture.")
contradictions = detect_signature_contradictions("Latency is 10ms. Latency is 200ms.")
```

## MCP Server Configuration

`praemissa-kuleshov-logos-graph` ships a zero-dependency stdio JSON-RPC 2.0 MCP server (`2026-07-28`) exposing: `praemissa_cascade`, `kuleshov_analyze_montage`, `signature_detect_contradictions`, `logos_lint_enthymemes`.

```json
{
  "mcpServers": {
    "praemissa-kuleshov-logos-graph": {
      "command": "praemissa-kuleshov-logos-graph-mcp",
      "args": []
    }
  }
}
```

## License

Licensed under **Apache-2.0** (see [LICENSE](LICENSE)).

- **Community Seed Tier:** Free for individuals, open-source projects, and organizations with `<200 employees` and `<$10M` annual revenue.
- **Commercial & Enterprise SLA:** Organizations exceeding those thresholds or requiring priority support, custom integrations, or compliance SLAs should review [LICENSE-COMMERCIAL.md](LICENSE-COMMERCIAL.md).
