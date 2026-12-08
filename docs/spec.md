# praemissa Technical Specification

**Package:** `praemissa` (`praemissa`) · **Version:** `1.0.1`

## Problem Statement

Multi-step reasoning chains and technical specs silently break when root assumptions fail or paragraphs contradict each other.

## Architecture & Modules

- `engine.py` — `run_praemissa_cascade`, `analyze_kuleshov_montage`, `detect_signature_contradictions`, `lint_logos_enthymemes`.
- `models.py` — `CascadeResult`, `MontageReport`, `ContradictionReport`, `EnthymemeReport`, `Finding`.

## Invariants & Verification

- Assumption-DAG cascade detects cycles and propagates invalidation transitively from `failed_roots`.
- Pure Python stdlib implementation with typed dataclasses.
