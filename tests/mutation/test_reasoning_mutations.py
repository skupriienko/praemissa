"""Mutation tests verifying cycle injection, polarity flip, and missing warrant detection."""

from __future__ import annotations

from praemissa_kuleshov_logos_graph.engine import (
    detect_signature_contradictions,
    lint_logos_enthymemes,
    run_praemissa_cascade,
)


def test_mutation_cycle_in_dag_detected() -> None:
    dag = {
        "A": {"depends_on": ["B"]},
        "B": {"depends_on": ["A"]},
    }
    res = run_praemissa_cascade(dag, ["A"])
    assert res.cycle_detected is True
    assert any(f.code == "PRAEMISSA_CYCLE_DETECTED" for f in res.findings)


def test_mutation_polarity_flip_triggers_contradiction() -> None:
    consistent_doc = "Gateway always enforces TLS.\n\nGateway must enforce TLS."
    assert detect_signature_contradictions(consistent_doc).consistent is True

    flipped_doc = "Gateway always enforces TLS.\n\nGateway never enforces TLS."
    assert detect_signature_contradictions(flipped_doc).consistent is False


def test_mutation_removing_universal_warrant_uncloses_enthymeme() -> None:
    warranted = "All caches expire. Redis is a cache, therefore Redis expires."
    unwarranted = "Redis is a cache, therefore Redis expires."
    assert lint_logos_enthymemes(warranted).unclosed_count == 0
    assert lint_logos_enthymemes(unwarranted).unclosed_count == 1
