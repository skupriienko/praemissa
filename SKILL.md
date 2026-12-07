---
name: praemissa-kuleshov-logos-graph
description: Zero-dependency BWI Reasoning & Rhetoric Suite: Praemissa assumption-DAG invalidation cascade, Kuleshov Montage transition analyzer, Signature contradiction detector, and Logos enthymeme linter.
---

# Skill: Praemissa + Kuleshov Montage + Signature + Logos

Use `praemissa-kuleshov-logos-graph` to propagate premise-failure invalidations across task DAGs, analyze rhetorical montage transitions, detect cross-paragraph claim contradictions, and extract hidden enthymeme premises.

## CLI Commands

```bash
# 1. Praemissa: propagate assumption failure cascade across a task DAG
praemissa-kuleshov-logos-graph cascade dag.json --failed P1 --json

# 2. Kuleshov Montage: analyze rhetorical transitions between paragraphs
praemissa-kuleshov-logos-graph montage doc.md --json

# 3. Signature: detect cross-paragraph claim contradictions
praemissa-kuleshov-logos-graph contradictions doc.md --json

# 4. Logos Linter: extract enthymeme hidden premises
praemissa-kuleshov-logos-graph enthymemes doc.md --json

# 5. Start MCP 2026-07-28 stdio server
praemissa-kuleshov-logos-graph-mcp
```
