# praemissa-kuleshov-logos-graph

Zero-dependency **BWI Reasoning & Rhetoric Suite** (Open-Core Apache-2.0) unifying four pillars:

1. **Praemissa (#190)**: Assumption-backed project task DAG with automatic invalidation cascade when a root premise fails.
2. **Montage Link / Kuleshov (#104)**: Rhetorical montage transition analyzer scoring adjacent paragraph coherence, transition markers, and orphan jumps.
3. **Signature (#136)**: Cross-paragraph cognitive-dissonance & claim contradiction detector catching opposing polarity assertions on the same subject.
4. **Logos Linter (#274)**: Enthymeme hidden-premise extractor identifying inferential connectors (`therefore`, `thus`, `hence`, `because`, `since`) and flagging unstated major premises.

## Usage

Requires Python `>= 3.11` with zero third-party runtime dependencies.

```bash
praemissa-kuleshov-logos-graph cascade dag.json --failed P1 --json
praemissa-kuleshov-logos-graph montage doc.md --json
praemissa-kuleshov-logos-graph contradictions doc.md --json
praemissa-kuleshov-logos-graph enthymemes doc.md --json
praemissa-kuleshov-logos-graph-mcp
```

## Licensing

- **Core**: Apache License, Version 2.0 ([LICENSE](LICENSE)).
- **Enterprise / Commercial**: Common Paper SLA v1.0 ([LICENSE-COMMERCIAL.md](LICENSE-COMMERCIAL.md)).
