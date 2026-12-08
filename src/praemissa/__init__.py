"""BWI Reasoning & Rhetoric Suite: Praemissa, Kuleshov Montage, Signature, Logos."""

from __future__ import annotations

from praemissa.engine import (
    analyze_kuleshov_montage,
    detect_signature_contradictions,
    lint_logos_enthymemes,
    run_praemissa_cascade,
)
from praemissa.license_guard import LicenseStatus, check_license
from praemissa.models import (
    CascadeResult,
    ContradictionReport,
    EnthymemeReport,
    Finding,
    MontageReport,
    MontageTransition,
    Severity,
)

__version__ = "1.0.1"

__all__ = [
    "CascadeResult",
    "ContradictionReport",
    "EnthymemeReport",
    "Finding",
    "LicenseStatus",
    "MontageReport",
    "MontageTransition",
    "Severity",
    "__version__",
    "analyze_kuleshov_montage",
    "check_license",
    "detect_signature_contradictions",
    "lint_logos_enthymemes",
    "run_praemissa_cascade",
]
