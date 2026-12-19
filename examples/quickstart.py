"""Quickstart example for praemissa."""

from praemissa import (
    analyze_kuleshov_montage,
    detect_signature_contradictions,
    lint_logos_enthymemes,
    run_praemissa_cascade,
)


def main() -> None:
    cascade = run_praemissa_cascade(
        nodes={
            "db_up": {"depends_on": []},
            "api_ready": {"depends_on": ["db_up"]},
        },
        failed_roots=["db_up"],
    )
    assert "api_ready" in cascade.invalidated_nodes  # noqa: S101

    montage = analyze_kuleshov_montage("Latency spiked.\n\nTherefore cache eviction was tuned.")
    assert montage.paragraph_count == 2  # noqa: S101

    contra = detect_signature_contradictions("All requests are authenticated. Some requests bypass auth.")
    assert isinstance(contra.consistent, bool)  # noqa: S101

    logos = lint_logos_enthymemes("Because the cache hit rate is high, latency must be low.")
    assert logos.enthymeme_count >= 0  # noqa: S101
    print("praemissa quickstart passed:", cascade.invalidated_nodes)


if __name__ == "__main__":
    main()
