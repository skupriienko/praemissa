"""Command-line interface for praemissa-kuleshov-logos-graph."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from praemissa_kuleshov_logos_graph import __version__
from praemissa_kuleshov_logos_graph.engine import (
    analyze_kuleshov_montage,
    detect_signature_contradictions,
    lint_logos_enthymemes,
    run_praemissa_cascade,
)


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="praemissa-kuleshov-logos-graph",
        description="BWI Reasoning & Rhetoric Suite (Praemissa DAG, Montage, Signature, Logos)",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    p_cas = sub.add_parser("cascade", help="Run Praemissa assumption-DAG invalidation cascade")
    p_cas.add_argument("dag_path", type=Path, help="Path to DAG JSON file")
    p_cas.add_argument("--failed", action="append", default=[], help="Failed root premise ID")
    p_cas.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output")

    for cmd_name, help_text in (
        ("montage", "Analyze Kuleshov rhetorical montage transitions"),
        ("contradictions", "Detect Signature cross-paragraph claim contradictions"),
        ("enthymemes", "Extract Logos Linter hidden enthymeme premises"),
    ):
        p = sub.add_parser(cmd_name, help=help_text)
        p.add_argument("doc_path", type=Path, help="Path to Markdown/text document")
        p.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output")

    p_hc = sub.add_parser("healthcheck", help="Check CLI readiness")
    p_hc.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output")

    return parser


def main(argv: list[str] | None = None) -> int:
    """Entry point for praemissa-kuleshov-logos-graph CLI."""
    parser = _build_parser()
    args = parser.parse_args(argv)

    if args.command == "healthcheck":
        payload = {"status": "ok", "version": __version__, "pillars": ["praemissa", "montage", "signature", "logos"]}
        if args.as_json:
            print(json.dumps(payload))
        else:
            print(f"praemissa-kuleshov-logos-graph {__version__} OK")
        return 0

    if args.command == "cascade":
        if not args.dag_path.is_file():
            print(f"Error: file not found: {args.dag_path}", file=sys.stderr)
            return 2
        dag_data = json.loads(args.dag_path.read_text(encoding="utf-8"))
        nodes = dict(dag_data.get("nodes") or dag_data)
        res = run_praemissa_cascade(nodes, list(args.failed))
        if args.as_json:
            print(json.dumps(res.to_dict()))
        else:
            print(f"Invalidated: {res.invalidated_nodes} | Surviving: {res.surviving_nodes}")
        return 0 if not res.cycle_detected else 1

    doc_path: Path = args.doc_path
    if not doc_path.is_file():
        print(f"Error: file not found: {doc_path}", file=sys.stderr)
        return 2
    text = doc_path.read_text(encoding="utf-8")

    if args.command == "montage":
        rep_m = analyze_kuleshov_montage(text)
        if args.as_json:
            print(json.dumps(rep_m.to_dict()))
        else:
            print(f"Montage: paragraphs={rep_m.paragraph_count}, orphan_jumps={rep_m.orphan_jumps}")
        return 0

    if args.command == "contradictions":
        rep_c = detect_signature_contradictions(text)
        if args.as_json:
            print(json.dumps(rep_c.to_dict()))
        else:
            print(f"Signature: consistent={rep_c.consistent}, contradictions={rep_c.contradiction_count}")
        return 0 if rep_c.consistent else 1

    if args.command == "enthymemes":
        rep_e = lint_logos_enthymemes(text)
        if args.as_json:
            print(json.dumps(rep_e.to_dict()))
        else:
            print(f"Logos: enthymemes={rep_e.enthymeme_count}, unclosed={rep_e.unclosed_count}")
        return 0

    return 2


if __name__ == "__main__":
    raise SystemExit(main())
