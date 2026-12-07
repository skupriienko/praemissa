"""Core 4-pillar reasoning & rhetoric engine: Praemissa, Montage, Signature, Logos."""

from __future__ import annotations

import re
from collections import deque
from typing import Any

from praemissa_kuleshov_logos_graph.models import (
    CascadeResult,
    ContradictionReport,
    EnthymemeReport,
    Finding,
    MontageReport,
    MontageTransition,
    Severity,
)

_STOPWORDS = frozenset(
    {
        "the",
        "a",
        "an",
        "and",
        "or",
        "but",
        "is",
        "are",
        "was",
        "were",
        "be",
        "to",
        "of",
        "in",
        "on",
        "for",
        "with",
        "as",
        "by",
        "that",
        "this",
        "it",
        "we",
        "you",
    }
)

_TRANSITION_MARKERS: dict[str, tuple[str, ...]] = {
    "causal": ("therefore", "thus", "hence", "consequently", "because", "since", "as a result"),
    "contrast": ("however", "nevertheless", "conversely", "on the other hand", "despite", "although", "yet"),
    "additive": ("furthermore", "moreover", "additionally", "in addition", "next", "similarly"),
}

_AFFIRMATIVE_RE = re.compile(r"\b([A-Za-z][A-Za-z0-9_-]{2,})\s+(must|always|is|are|can|will)\b", re.IGNORECASE)
_NEGATIVE_RE = re.compile(
    r"\b([A-Za-z][A-Za-z0-9_-]{2,})\s+(must not|never|is not|are not|cannot|will not|mustn't|can't)\b",
    re.IGNORECASE,
)
_ENTHYMEME_RE = re.compile(
    r"(?i)\b(therefore|thus|hence|consequently|because|since)\b[,:]?\s+([^.!?]+[.!?]?)"
)


def _split_paragraphs(text: str) -> list[str]:
    return [p.strip() for p in re.split(r"\n\s*\n", text.strip()) if p.strip()]


def _content_tokens(text: str) -> set[str]:
    words = re.findall(r"[a-z0-9_]+", text.lower())
    return {w for w in words if len(w) > 2 and w not in _STOPWORDS}


def run_praemissa_cascade(nodes: dict[str, dict[str, Any]], failed_roots: list[str]) -> CascadeResult:
    """Propagate premise-failure invalidations across a dependency DAG.

    ``nodes`` maps ``node_id -> {"depends_on": [parent_ids...], ...}``.
    """
    children: dict[str, list[str]] = {nid: [] for nid in nodes}
    in_degree: dict[str, int] = {nid: 0 for nid in nodes}
    findings: list[Finding] = []

    for nid, meta in nodes.items():
        deps = [str(d) for d in (meta.get("depends_on") or [])]
        for dep in deps:
            if dep not in nodes:
                findings.append(
                    Finding(
                        code="PRAEMISSA_UNKNOWN_DEPENDENCY",
                        severity=Severity.ERROR,
                        message=f"Node '{nid}' depends on unknown premise '{dep}'.",
                        pillar="praemissa",
                        location=nid,
                    )
                )
                continue
            children[dep].append(nid)
            in_degree[nid] += 1

    # Kahn's topological check for cycles
    q_topo = deque(sorted(nid for nid, deg in in_degree.items() if deg == 0))
    visited_count = 0
    deg_copy = dict(in_degree)
    while q_topo:
        cur = q_topo.popleft()
        visited_count += 1
        for nxt in sorted(children.get(cur, [])):
            deg_copy[nxt] -= 1
            if deg_copy[nxt] == 0:
                q_topo.append(nxt)
    cycle_detected = visited_count != len(nodes)
    if cycle_detected:
        findings.append(
            Finding(
                code="PRAEMISSA_CYCLE_DETECTED",
                severity=Severity.ERROR,
                message="Assumption DAG contains a cyclic dependency.",
                pillar="praemissa",
            )
        )

    # BFS invalidation cascade from failed_roots
    invalidated: set[str] = set()
    q_fail = deque(r for r in failed_roots if r in nodes)
    for r in failed_roots:
        if r not in nodes:
            findings.append(
                Finding(
                    code="PRAEMISSA_UNKNOWN_FAILED_ROOT",
                    severity=Severity.WARNING,
                    message=f"Failed root '{r}' does not exist in DAG.",
                    pillar="praemissa",
                    location=r,
                )
            )
    while q_fail:
        cur = q_fail.popleft()
        if cur in invalidated:
            continue
        invalidated.add(cur)
        for nxt in children.get(cur, []):
            if nxt not in invalidated:
                q_fail.append(nxt)

    invalidated_sorted = sorted(invalidated)
    surviving_sorted = sorted(nid for nid in nodes if nid not in invalidated)
    return CascadeResult(
        failed_roots=list(failed_roots),
        invalidated_nodes=invalidated_sorted,
        surviving_nodes=surviving_sorted,
        cycle_detected=cycle_detected,
        findings=findings,
    )


def analyze_kuleshov_montage(text: str) -> MontageReport:
    """Analyze rhetorical montage transitions across adjacent paragraphs."""
    paragraphs = _split_paragraphs(text)
    transitions: list[MontageTransition] = []
    findings: list[Finding] = []
    orphan_jumps = 0

    for idx in range(len(paragraphs) - 1):
        p_a = paragraphs[idx]
        p_b = paragraphs[idx + 1]
        tok_a = _content_tokens(p_a)
        tok_b = _content_tokens(p_b)
        union = tok_a | tok_b
        overlap = round(len(tok_a & tok_b) / len(union), 4) if union else 0.0

        lower_b = p_b.lower()
        relation = "juxtaposition"
        for rel_name, markers in _TRANSITION_MARKERS.items():
            if any(lower_b.startswith(m) or f" {m} " in lower_b[:120] for m in markers):
                relation = rel_name
                break

        coherent = overlap >= 0.05 or relation != "juxtaposition"
        if not coherent:
            orphan_jumps += 1
            findings.append(
                Finding(
                    code="MONTAGE_ORPHAN_JUMP",
                    severity=Severity.WARNING,
                    message=f"Abrupt unbridged transition between paragraph {idx + 1} and {idx + 2}.",
                    pillar="kuleshov-montage",
                    location=f"P{idx + 1}->P{idx + 2}",
                )
            )

        transitions.append(
            MontageTransition(
                from_index=idx + 1,
                to_index=idx + 2,
                relation=relation,
                lexical_overlap=overlap,
                coherent=coherent,
            )
        )

    avg_overlap = round(sum(t.lexical_overlap for t in transitions) / len(transitions), 4) if transitions else 1.0
    return MontageReport(
        paragraph_count=len(paragraphs),
        average_overlap=avg_overlap,
        orphan_jumps=orphan_jumps,
        transitions=transitions,
        findings=findings,
    )


def detect_signature_contradictions(text: str) -> ContradictionReport:
    """Detect cross-paragraph polarity contradictions on the same subject."""
    paragraphs = _split_paragraphs(text)
    assertions: dict[str, list[tuple[int, str, str]]] = {}
    findings: list[Finding] = []

    for p_idx, para in enumerate(paragraphs, start=1):
        for m in _NEGATIVE_RE.finditer(para):
            subj = m.group(1).lower()
            if subj not in _STOPWORDS:
                assertions.setdefault(subj, []).append((p_idx, "negative", m.group(0)))
        for m in _AFFIRMATIVE_RE.finditer(para):
            subj = m.group(1).lower()
            verb = m.group(2).lower()
            if subj not in _STOPWORDS:
                # Skip if this exact span is part of a negative match ("is not", "must not")
                span_tail = para[m.end() : m.end() + 5].lower()
                if verb in ("is", "are", "must", "will") and span_tail.startswith(" not"):
                    continue
                assertions.setdefault(subj, []).append((p_idx, "affirmative", m.group(0)))

    for subj, records in sorted(assertions.items()):
        pols = {pol for _, pol, _ in records}
        if "affirmative" in pols and "negative" in pols:
            aff = next(r for r in records if r[1] == "affirmative")
            neg = next(r for r in records if r[1] == "negative")
            findings.append(
                Finding(
                    code="SIGNATURE_CLAIM_CONTRADICTION",
                    severity=Severity.ERROR,
                    message=(
                        f"Contradictory claims for '{subj}': P{aff[0]} ('{aff[2]}') vs P{neg[0]} ('{neg[2]}')."
                    ),
                    pillar="signature",
                    location=f"P{aff[0]}/P{neg[0]}",
                )
            )

    return ContradictionReport(
        consistent=len(findings) == 0,
        contradiction_count=len(findings),
        findings=findings,
    )


def lint_logos_enthymemes(text: str) -> EnthymemeReport:
    """Extract inferential connectors and flag unclosed enthymemes lacking explicit warrants."""
    paragraphs = _split_paragraphs(text)
    findings: list[Finding] = []
    enthymeme_count = 0
    unclosed_count = 0

    for p_idx, para in enumerate(paragraphs, start=1):
        for m in _ENTHYMEME_RE.finditer(para):
            enthymeme_count += 1
            connector = m.group(1).lower()
            clause = m.group(2).strip()
            # Heuristic: a closed syllogism includes a universal warrant ("all ", "every ", "because ... and ...")
            has_warrant = any(w in para.lower() for w in ("all ", "every ", "always ", "rule:", "warrant:"))
            if not has_warrant:
                unclosed_count += 1
                findings.append(
                    Finding(
                        code="LOGOS_UNSTATED_PREMISE",
                        severity=Severity.WARNING,
                        message=(
                            f"Enthymeme in P{p_idx} via '{connector}' ('{clause[:60]}') "
                            "lacks explicit universal major premise."
                        ),
                        pillar="logos-linter",
                        location=f"P{p_idx}",
                    )
                )

    return EnthymemeReport(
        enthymeme_count=enthymeme_count,
        unclosed_count=unclosed_count,
        findings=findings,
    )
