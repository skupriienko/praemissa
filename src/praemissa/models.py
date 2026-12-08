"""Data models for Praemissa DAG, Kuleshov Montage, Signature, and Logos Linter."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from enum import StrEnum
from typing import Any


class Severity(StrEnum):
    """Finding severity."""

    ERROR = "error"
    WARNING = "warning"
    INFO = "info"


@dataclass(frozen=True, slots=True)
class Finding:
    """Single deterministic reasoning/rhetoric finding."""

    code: str
    severity: Severity
    message: str
    pillar: str
    location: str | None = None

    def to_dict(self) -> dict[str, Any]:
        """Serialize finding."""
        return {
            "code": self.code,
            "severity": self.severity.value,
            "message": self.message,
            "pillar": self.pillar,
            "location": self.location,
        }


@dataclass(frozen=True, slots=True)
class CascadeResult:
    """Result of Praemissa assumption-DAG invalidation cascade."""

    failed_roots: list[str]
    invalidated_nodes: list[str]
    surviving_nodes: list[str]
    cycle_detected: bool
    findings: list[Finding] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        """Serialize cascade result."""
        return {
            "failed_roots": self.failed_roots,
            "invalidated_nodes": self.invalidated_nodes,
            "surviving_nodes": self.surviving_nodes,
            "cycle_detected": self.cycle_detected,
            "findings": [f.to_dict() for f in self.findings],
        }


@dataclass(frozen=True, slots=True)
class MontageTransition:
    """Transition analysis between two adjacent paragraphs."""

    from_index: int
    to_index: int
    relation: str
    lexical_overlap: float
    coherent: bool

    def to_dict(self) -> dict[str, Any]:
        """Serialize transition."""
        return asdict(self)


@dataclass(frozen=True, slots=True)
class MontageReport:
    """Kuleshov Montage transition report."""

    paragraph_count: int
    average_overlap: float
    orphan_jumps: int
    transitions: list[MontageTransition]
    findings: list[Finding] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        """Serialize montage report."""
        return {
            "paragraph_count": self.paragraph_count,
            "average_overlap": self.average_overlap,
            "orphan_jumps": self.orphan_jumps,
            "transitions": [t.to_dict() for t in self.transitions],
            "findings": [f.to_dict() for f in self.findings],
        }


@dataclass(frozen=True, slots=True)
class ContradictionReport:
    """Signature cross-paragraph contradiction report."""

    consistent: bool
    contradiction_count: int
    findings: list[Finding] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        """Serialize contradiction report."""
        return {
            "consistent": self.consistent,
            "contradiction_count": self.contradiction_count,
            "findings": [f.to_dict() for f in self.findings],
        }


@dataclass(frozen=True, slots=True)
class EnthymemeReport:
    """Logos Linter enthymeme hidden-premise report."""

    enthymeme_count: int
    unclosed_count: int
    findings: list[Finding] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        """Serialize enthymeme report."""
        return {
            "enthymeme_count": self.enthymeme_count,
            "unclosed_count": self.unclosed_count,
            "findings": [f.to_dict() for f in self.findings],
        }
