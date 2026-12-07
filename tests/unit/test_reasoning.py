"""Unit tests for Praemissa DAG, Kuleshov Montage, Signature, Logos, and license guard."""

from __future__ import annotations

import pytest

from praemissa_kuleshov_logos_graph.engine import (
    analyze_kuleshov_montage,
    detect_signature_contradictions,
    lint_logos_enthymemes,
    run_praemissa_cascade,
)
from praemissa_kuleshov_logos_graph.license_guard import check_license


def test_praemissa_invalidation_cascade_propagates() -> None:
    dag = {
        "P1": {"depends_on": []},
        "P2": {"depends_on": []},
        "T1": {"depends_on": ["P1"]},
        "T2": {"depends_on": ["T1"]},
        "T3": {"depends_on": ["P2"]},
    }
    res = run_praemissa_cascade(dag, ["P1"])
    assert res.cycle_detected is False
    assert res.invalidated_nodes == ["P1", "T1", "T2"]
    assert res.surviving_nodes == ["P2", "T3"]


def test_kuleshov_montage_detects_causal_and_orphan_transitions() -> None:
    doc = (
        "Cache latency spiked after deployment.\n\n"
        "Therefore cache eviction policies must be tuned immediately.\n\n"
        "Bananas grow in tropical climates."
    )
    rep = analyze_kuleshov_montage(doc)
    assert rep.paragraph_count == 3
    assert rep.transitions[0].relation == "causal"
    assert rep.transitions[0].coherent is True
    assert rep.orphan_jumps == 1


def test_signature_detects_polarity_contradiction() -> None:
    doc = "Parser must validate UTF-8 strictly.\n\nHowever, Parser must not validate input at runtime."
    rep = detect_signature_contradictions(doc)
    assert rep.consistent is False
    assert rep.contradiction_count == 1


def test_logos_linter_flags_unclosed_enthymeme() -> None:
    doc = "Socrates is mortal, therefore Socrates will perish."
    rep = lint_logos_enthymemes(doc)
    assert rep.enthymeme_count == 1
    assert rep.unclosed_count == 1


def test_logos_linter_accepts_closed_syllogism_with_warrant() -> None:
    doc = "All humans are mortal. Socrates is human, therefore Socrates is mortal."
    rep = lint_logos_enthymemes(doc)
    assert rep.enthymeme_count == 1
    assert rep.unclosed_count == 0


def test_license_guard_enforcement(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("PRAEMISSA_GATE_ENFORCE_LICENSE", "0")
    assert check_license().authorized is True

    monkeypatch.setenv("PRAEMISSA_GATE_ENFORCE_LICENSE", "1")
    monkeypatch.delenv("PRAEMISSA_GATE_LICENSE_KEY", raising=False)
    assert check_license().authorized is False

    monkeypatch.setenv("PRAEMISSA_GATE_LICENSE_KEY", "praemissa_gate_live_0123456789abcdef")
    assert check_license().authorized is True
