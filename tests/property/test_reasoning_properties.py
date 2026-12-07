"""Property-based tests for DAG partition invariants and montage bounds."""

from __future__ import annotations

from praemissa_kuleshov_logos_graph.engine import analyze_kuleshov_montage, run_praemissa_cascade


def test_property_invalidated_plus_surviving_equals_all_nodes() -> None:
    dag = {f"N{i}": {"depends_on": [f"N{i - 1}"] if i > 0 else []} for i in range(10)}
    for root in ("N0", "N4", "N9"):
        res = run_praemissa_cascade(dag, [root])
        assert set(res.invalidated_nodes) | set(res.surviving_nodes) == set(dag.keys())
        assert set(res.invalidated_nodes).isdisjoint(set(res.surviving_nodes))


def test_property_montage_overlap_bounded_zero_to_one() -> None:
    doc = "Alpha beta gamma.\n\nAlpha beta delta.\n\nEpsilon zeta eta."
    rep = analyze_kuleshov_montage(doc)
    for t in rep.transitions:
        assert 0.0 <= t.lexical_overlap <= 1.0
