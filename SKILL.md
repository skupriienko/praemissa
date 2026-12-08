---
name: praemissa
description: Zero-dependency BWI Reasoning & Rhetoric Suite: Praemissa assumption-DAG invalidation cascade, Kuleshov Montage transition analyzer, Signature contradiction detector, and Logos enthymeme linter.
---

# Skill: Praemissa + Kuleshov Montage + Signature + Logos

Use `praemissa` to propagate premise-failure invalidations across task DAGs, analyze rhetorical montage transitions, detect cross-paragraph claim contradictions, and extract hidden enthymeme premises.

## CLI Commands

```bash
# 1. Praemissa: propagate assumption failure cascade across a task DAG
praemissa cascade dag.json --failed P1 --json

# 2. Kuleshov Montage: analyze rhetorical transitions between paragraphs
praemissa montage doc.md --json

# 3. Signature: detect cross-paragraph claim contradictions
praemissa contradictions doc.md --json

# 4. Logos Linter: extract enthymeme hidden premises
praemissa enthymemes doc.md --json

# 5. Start MCP 2026-07-28 stdio server
praemissa-mcp
```
