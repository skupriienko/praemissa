# Architecture: praemissa

This document specifies the internal architecture, assumption-DAG invalidation cascade, Kuleshov rhetorical montage analyzer, cross-paragraph contradiction detector, Logos enthymeme linter, CLI/MCP interfaces, and AIAG-VDA FMEA for `praemissa` (`v1.0.2`).

---

## 1. Architectural Overview

`praemissa` is a **zero-runtime-dependency Python (`>=3.11`) logical-consistency and premise verification engine** (`dependencies = []` in `pyproject.toml`). It catches hidden reasoning failures in technical specs, RFCs, and multi-step agent plans before they ship—running four deterministic analyzers inside `engine.py` over both the `praemissa` CLI and the `praemissa-mcp` Stdio JSON-RPC 2.0 server.

---

## 2. End-to-End Analysis Pipeline

```text
  +----------------------------+     +----------------------------+
  | Assumption DAG / Spec Text | --> | cli.py (praemissa) /       |
  | Multi-Paragraph Prose      |     | mcp_server.py (Stdio MCP)  |
  +----------------------------+     +----------------------------+
                                                  |
          +-------------------+-------------------+-------------------+
          v                   v                   v                   v
  +---------------+   +---------------+   +---------------+   +---------------+
  | run_praemissa |   | analyze_      |   | detect_       |   | lint_logos_   |
  | _cascade()    |   | kuleshov_     |   | signature_    |   | enthymemes()  |
  | DAG invalid-  |   | montage()     |   | contradictions|   | Unstated      |
  | ation BFS     |   | Transition    |   | () Cross-para |   | premise check |
  +-------+-------+   +-------+-------+   +-------+-------+   +-------+-------+
          |                   |                   |                   |
          +-------------------+-------------------+-------------------+
                                                  |
                                                  v
                                     +----------------------------+
                                     | models.py + license_guard  |
                                     | CascadeResult / Reports    |
                                     | Deterministic JSON Verdict |
                                     +----------------------------+
```

---

## 3. Core Module Responsibilities (`src/praemissa/`)

| Module | Key Symbols / Responsibility |
| :--- | :--- |
| `src/praemissa/engine.py` | Core analyzer implementing `run_praemissa_cascade()`, `analyze_kuleshov_montage()`, `detect_signature_contradictions()`, and `lint_logos_enthymemes()`. |
| `src/praemissa/models.py` | Typed dataclasses: `CascadeResult`, `MontageReport`, `ContradictionReport`, `EnthymemeReport`, and `Finding`. |
| `src/praemissa/cli.py` | `praemissa` CLI entrypoint (`cascade`, `montage`, `contradictions`, `enthymemes`, `healthcheck`). |
| `src/praemissa/mcp_server.py` | `praemissa-mcp` Stdio JSON-RPC 2.0 server exposing all four deterministic analyzers. |
| `src/praemissa/license_guard.py` | Open-core / commercial license guard (`Apache-2.0` / `LICENSE-COMMERCIAL.md`). |

---

## 4. Analytical Capabilities & Invariants

1. **Assumption-DAG Invalidation (`run_praemissa_cascade`):** Propagates failed root assumptions downstream along `depends_on` edges deterministically so every affected dependent node appears in `invalidated_nodes`.
2. **Kuleshov Montage Transitions (`analyze_kuleshov_montage`):** Evaluates adjacent-paragraph rhetorical leaps and juxtaposition effects across multi-paragraph prose.
3. **Cross-Paragraph Contradiction Detection (`detect_signature_contradictions`):** Flags opposing assertions (e.g., universal `"All requests..."` vs existential exception `"Some requests bypass..."`) inside the same specification.
4. **Logos Enthymeme Linting (`lint_logos_enthymemes`):** Surfaces causal or inferential leaps (`because ... must ...`) where an implicit major premise/warrant is omitted.

---

## 5. AIAG-VDA Failure Mode & Effects Analysis (FMEA)

| Failure Mode | Potential Effect | Root Cause | Severity | Mitigation | Verification |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Unpropagated root failure | Stale dependent assumption | Manual DAG tracking | High | BFS invalidation cascade (`engine.py`) | Cascade unit tests |
| Silent spec contradiction | Conflicting implementation | Opposing paragraphs | High | `detect_signature_contradictions()` | Contradiction fixtures |
| Hidden enthymeme leap | Unverified engineering claim | Omitted warrant | Medium | `lint_logos_enthymemes()` | Enthymeme tests |
| Abrupt montage jump | Reader misinterpretation | Missing transition link | Low | `analyze_kuleshov_montage()` | Montage unit tests |
| Cyclic assumption DAG | Infinite traversal | Circular `depends_on` | High | Visited-set guard in cascade | Edge-case test |
| Missing/invalid JSON input | Unhandled CLI crash | Bad argument payload | Medium | Explicit validation + exit `2` | CLI error tests |

---

## 6. Exit Codes & Integration

| Exit Code | Meaning | Action |
| :--- | :--- | :--- |
| `0` | Analysis completed cleanly with no blocking findings | Consume JSON report |
| `1` | Contradictions, invalidated nodes, or enthymeme findings reported | Review `Finding` diagnostics |
| `2` | Invalid CLI flag or unreadable input | Run `praemissa --help` |

---

## 7. Related Documentation

- [README](../README.md) — overview, quickstart, CLI/MCP usage, and competitive matrix
- [Specification](spec.md) — formal data model and rule contract
- [Quickstart Example](../examples/quickstart.py) — runnable end-to-end script
- [Competitive Research](COMPETITIVE_RESEARCH.md) — comparison vs `toulmin-argument`, `Toulmini`, `oAMF`, and `Lean`/`Coq`

## 8. Operational Constraints

- Zero runtime Python dependencies (`dependencies = []`, Python `>=3.11`).
- Offline deterministic heuristic analysis: does not invoke external LLMs or NLI transformer models.
- Strict `mypy` typing (`strict = true`) and `ruff` security/style checks (`S` rules enabled) in `pyproject.toml`.
- Dual-licensed under `Apache-2.0` / `LICENSE-COMMERCIAL.md` (see `license_guard.py`).

## 9. Verification Summary

- Run `pytest -v --strict-markers` and `mypy src/praemissa` to verify all analyzers and strict types.
- Run `python examples/quickstart.py` and `praemissa healthcheck` as quick smoke checks.

## 10. Supported Interfaces

- Python SDK: `from praemissa import run_praemissa_cascade, analyze_kuleshov_montage, detect_signature_contradictions, lint_logos_enthymemes`.
- CLI: `praemissa cascade | montage | contradictions | enthymemes | healthcheck`.
- MCP: `praemissa-mcp` over Stdio JSON-RPC 2.0.
- All four analyzers execute offline in pure Python stdlib (`>=3.11`) with deterministic JSON output.
- Refer to `docs/spec.md` for formal rule identifiers and severity thresholds.
