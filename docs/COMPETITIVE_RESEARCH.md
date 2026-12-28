# Competitive Research: praemissa

**Document Type:** Argument Mining, Toulmin Modeling & Premise Verification Analysis  
**Target System:** `praemissa` — zero-dependency Python (`>=3.11`) engine combining assumption-DAG invalidation cascades, Kuleshov rhetorical montage analysis, cross-paragraph contradiction detection, and Logos enthymeme linting over CLI and Stdio MCP.

---

## 1. Executive Summary

Technical specifications, RFCs, and multi-step agent plans fail silently when a root assumption is invalidated without propagating downstream, when two paragraphs contradict each other, or when an argument omits its implicit warrant (enthymeme). Existing tools split across three camps: lightweight **Toulmin schema libraries** (`toulmin-argument`), **LLM-enforced MCP reasoning loops** (`Toulmini`), heavy **academic argument-mining platforms** (**oAMF**), and **formal theorem provers** (**Lean 4**, **Coq**).

`praemissa` fills the **deterministic, zero-dependency local pre-flight** wedge: offering assumption-DAG invalidation cascades, Kuleshov montage analysis, cross-paragraph contradiction checks, and Logos enthymeme linting without transformer weights, external API calls, or formal proof-assistant overhead.

---

## 2. Key Research Findings

1. **Toulmin's model decomposes implicit warrants behind enthymemes.** In natural prose and engineering RFCs, writers routinely supply *Grounds* and a *Claim* while omitting the *Warrant* (hidden premise). Exposing those omitted links deterministically improves specification auditability.
   - Source: https://plato.stanford.edu/entries/argumentation/
2. **`toulmin-argument` provides a dependency-free Python dataclass schema for Toulmin fields.** Implemented in pure Python stdlib (`3.9+`), it attaches `claim`, `grounds`, `warrant`, `rebuttal`, and `qualifier` to system decisions, though it does not perform automated DAG invalidation or contradiction scanning.
   - Source: https://github.com/skunkworks-powerweave/toulmin-argument
3. **`Toulmini` wraps Toulmin reasoning inside an MCP server for LLMs.** By stepping models sequentially through Data -> Claim -> Warrant/Backing with circuit breakers, it enforces structured reasoning during generation rather than auditing static spec documents offline.
   - Source: https://github.com/Hmbown/Toulmini
4. **The Open Argument Mining Framework (oAMF) unifies academic AM pipelines.** Presented at ACL, oAMF makes heterogeneous argument-mining models interoperable, yet targets research experiments with heavier ML dependencies rather than zero-dep CI/CD gates.
   - Source: https://aclanthology.org/2023.acl-demo.37/
5. **Formal theorem provers (`Lean 4`, `Coq`) provide absolute soundness at high specification cost.** Encoding arbitrary natural-language RFCs into dependent types is impractical for day-to-day technical reviews, leaving a gap for fast deterministic heuristics.
   - Source: https://github.com/leanprover/lean4
6. **Dependency-graph invalidation (`depends_on`) isolates cascading failures quickly.** Propagating a failed root assumption across an explicit DAG surfaces impacted downstream claims immediately before teams build on invalidated premises.
   - Source: https://en.wikipedia.org/wiki/Directed_acyclic_graph

---

## 3. Competitor Profiles

### 3.1 `toulmin-argument` (`skunkworks-powerweave/toulmin-argument`)

- **Architecture:** Zero-dependency Python stdlib dataclasses modeling Toulmin primitives (`claim`, `grounds`, `warrant`, `rebuttal`, `qualifier`).
- **Strengths:** Minimal footprint and clean explainable-AI (XAI) audit trails.
- **Gaps vs `praemissa`:** Passive data container only; no assumption-DAG invalidation cascade, no contradiction detector, no Kuleshov montage analyzer, and no CLI/MCP server.
- **Source:** https://github.com/skunkworks-powerweave/toulmin-argument

### 3.2 `Toulmini` (`Hmbown/Toulmini`)

- **Architecture:** MCP server steering LLMs through sequential Toulmin reasoning stages with circuit breakers.
- **Strengths:** Enforces structured step-by-step argument construction during live LLM sessions.
- **Gaps vs `praemissa`:** Focused on interactive generation loops rather than deterministic offline analysis of existing prose or assumption DAGs.
- **Source:** https://github.com/Hmbown/Toulmini

### 3.3 Open Argument Mining Framework (`oAMF`)

- **Architecture:** Modular ACL-published platform unifying heterogeneous ML/NLP argument-mining components.
- **Strengths:** Extensible academic framework for comparing transformer-based AM methods.
- **Gaps vs `praemissa`:** Heavy research/ML dependencies; no zero-dep CLI or Stdio MCP server for engineering specs.
- **Source:** https://aclanthology.org/2023.acl-demo.37/

### 3.4 Lean 4 / Coq Formal Provers

- **Architecture:** Dependent-type interactive theorem provers verifying mathematically formalized statements.
- **Strengths:** Machine-checked absolute logical soundness.
- **Gaps vs `praemissa`:** Cannot ingest raw natural-language RFCs or multi-paragraph specs directly without manual formalization.
- **Source:** https://github.com/leanprover/lean4

---

## 4. Multi-Dimensional Comparison Matrix

| Dimension | `praemissa` | `toulmin-argument` | `Toulmini` (MCP) | `oAMF` | `Lean 4` / `Coq` |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Assumption-DAG invalidation** | Built-in | No | No | No | Heavy spec |
| **Kuleshov montage transitions** | Built-in | No | No | No | No |
| **Cross-paragraph contradiction** | Built-in | No | No | Partial | Formal only |
| **Logos enthymeme linting** | Built-in | Manual | Prompted | ML pipeline | No |
| **Ingests raw prose directly** | Yes | No | Interactive | Yes (ML) | No |
| **Stdio MCP server** | Built-in | No | Built-in | No | No |
| **Runtime dependencies** | `0` (stdlib) | `0` (stdlib) | MCP runtime | ML stack | Prover toolchain |
| **Absolute formal proof** | No (heuristic) | No | No | No | Yes |
| **Offline deterministic run** | Yes | Yes | Depends on LLM | Local ML | Yes |

---

## 5. When Competitors Are Strictly Superior

- Choose **Lean 4 / Coq** when mathematical soundness of formalized specifications or cryptographic/compiler invariants is required.
- Choose **oAMF** when benchmarking transformer-based NLP argument-mining pipelines in academic research.
- Choose **`Toulmini`** when constraining live LLM generation sessions to produce explicit Toulmin traces interactively.
- Choose **`toulmin-argument`** when you only need minimal Python dataclasses to attach structured rationale fields to application logs.

---

## 6. Hybrid Spec-Review Workflow

1. Run **`praemissa`** locally (CLI or `praemissa-mcp`) to catch assumption-DAG cascades, contradictions, and unstated enthymemes in draft RFCs and specs.
2. Promote critical high-assurance invariants into formal verification (**Lean 4** / **Coq** / property tests) once prose stabilizes.
3. Re-run `python examples/quickstart.py` and `pytest -v` in CI to keep reasoning checks deterministic.

---

## 7. Verification & Benchmark Posture

`praemissa` publishes no fabricated competitor accuracy benchmarks. Local checks verify deterministic DAG cascade propagation, montage paragraph counts, contradiction flags, and enthymeme counts.

---

## 8. Verified Primary Sources

- https://plato.stanford.edu/entries/argumentation/
- https://github.com/skunkworks-powerweave/toulmin-argument
- https://github.com/Hmbown/Toulmini
- https://aclanthology.org/2023.acl-demo.37/
- https://github.com/leanprover/lean4
- https://en.wikipedia.org/wiki/Directed_acyclic_graph

---

## 9. Maintenance & Re-Evaluation Triggers

- Re-evaluate heuristic contradiction and enthymeme patterns when new lightweight zero-dependency argument-mining techniques emerge.
- Keep honest boundary notes that `praemissa` complements—rather than replaces—formal theorem provers and human legal/engineering review.

---

## 10. Quick Pre-Flight Spec Checklist

| Analyzer | Target | Risk Mitigated |
| :--- | :--- | :--- |
| `run_praemissa_cascade` | Assumption DAG (`depends_on`) | Stale downstream claims |
| `analyze_kuleshov_montage` | Paragraph transitions | Unjustified rhetorical leaps |
| `detect_signature_contradictions` | Cross-paragraph prose | Opposing requirements |
| `lint_logos_enthymemes` | Inferential clauses | Omitted warrants/premises |
- Re-verify `examples/quickstart.py` and `praemissa healthcheck` on each release.
- Ensure `docs/ARCHITECTURE.md` stays aligned with `src/praemissa/engine.py`.
