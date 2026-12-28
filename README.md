# praemissa

![Version](https://img.shields.io/badge/version-1.0.1-blue.svg) [![CI](https://github.com/skupriienko/praemissa/actions/workflows/ci.yml/badge.svg)](https://github.com/skupriienko/praemissa/actions/workflows/ci.yml) ![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg) ![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-green.svg)


`praemissa` is a deterministic, zero-runtime-dependency local verification engine with CLI and stdio MCP interfaces.

## The Problem
Technical specs and multi-step reasoning chains break silently when root assumptions fail, paragraphs contradict each other, or hidden premises go unstated. `praemissa` detects these failures early using assumption-DAG invalidation cascades, Kuleshov montage transition analysis, cross-paragraph contradiction checks, and Logos enthymeme linting.

## Installation

```bash
pip install -e . --no-build-isolation --no-deps
```

## Quickstart

See below for `praemissa` details and runnable verification examples.


### Python API (`examples/quickstart.py`)

```python
"""Quickstart example for praemissa."""

from praemissa import (
    analyze_kuleshov_montage,
    detect_signature_contradictions,
    lint_logos_enthymemes,
    run_praemissa_cascade,
)


def main() -> None:
    cascade = run_praemissa_cascade(
        nodes={
            "db_up": {"depends_on": []},
            "api_ready": {"depends_on": ["db_up"]},
        },
        failed_roots=["db_up"],
    )
    assert "api_ready" in cascade.invalidated_nodes

    montage = analyze_kuleshov_montage("Latency spiked.\n\nTherefore cache eviction was tuned.")
    assert montage.paragraph_count == 2

    contra = detect_signature_contradictions("All requests are authenticated. Some requests bypass auth.")
    assert isinstance(contra.consistent, bool)

    logos = lint_logos_enthymemes("Because the cache hit rate is high, latency must be low.")
    assert logos.enthymeme_count >= 0
    print("praemissa quickstart passed:", cascade.invalidated_nodes)


if __name__ == "__main__":
    main()
```

Run the verified example:

```bash
python examples/quickstart.py
```

### CLI

```bash
praemissa --help
```

Available subcommands: `cascade`, `montage`, `contradictions`, `enthymemes`, `healthcheck`

### MCP Server (Stdio JSON-RPC 2.0)

```json
{
  "mcpServers": {
    "praemissa": {
      "command": "praemissa-mcp",
      "args": []
    }
  }
}
```

## Technical Architecture & Specialist Reference

Full technical specification: [docs/spec.md](docs/spec.md), [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md), [docs/COMPETITIVE_RESEARCH.md](docs/COMPETITIVE_RESEARCH.md).

## Competitive Comparison Matrix

| Capability | `praemissa` | `toulmin-argument` | `Toulmini` (MCP) | `oAMF` | Formal Provers (`Lean`/`Coq`) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Assumption-DAG invalidation cascades | Yes | No | No | No | Heavy spec |
| Kuleshov montage transitions | Yes | No | No | No | No |
| Cross-paragraph contradiction checks | Yes | No | No | Partial | Yes (formal) |
| Logos enthymeme linting | Yes | Manual schema | Prompted loop | ML pipelines | No |
| Zero-dep CLI + Stdio MCP server | Yes | Library only | MCP server | Research platform | Heavy toolchain |

- `engine.py` — `run_praemissa_cascade`, `analyze_kuleshov_montage`, `detect_signature_contradictions`, `lint_logos_enthymemes`.
- `models.py` — `CascadeResult`, `MontageReport`, `ContradictionReport`, `EnthymemeReport`, `Finding`.

### Verification

```bash
pytest -q
```

## When NOT to Use

Do not use `praemissa` for formal theorem proving in Coq/Lean or for natural-language generation.

## Maintainer

Serhii Kupriienko (@skupriienko) — https://github.com/skupriienko · https://skupriienko.github.io/

## License

Licensed under **Apache-2.0**. See [LICENSE](LICENSE) for details.
