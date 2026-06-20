"""Orchestrator: reproduces every modelled number in the paper.

    cd simulation
    uv run run_all.py

Writes output/results.json and output/figures/. The population is seeded
(analyses.SEED), so the run is reproducible to the last digit.
"""
from __future__ import annotations

import json
from pathlib import Path

from analyses import run
from figures import plot_collapse, plot_detection, plot_agency

OUT = Path(__file__).parent / "output"


def main() -> None:
    (OUT / "figures").mkdir(parents=True, exist_ok=True)
    results = run()
    (OUT / "results.json").write_text(json.dumps(results, indent=2))
    plot_collapse(results, str(OUT / "figures" / "collapse.png"))
    plot_detection(results, str(OUT / "figures" / "detection.png"))
    plot_agency(results, str(OUT / "figures" / "agency.png"))

    c, d, a = results["collapse"], results["detection"], results["agency"]
    print("ARTIFACT COLLAPSE")
    print(f"  validity weak AI -> strong AI : {c['validity_weak_ai']:.3f} -> {c['validity_strong_ai']:.3f}")
    print(f"  substitution at strong AI     : {c['substitution_strong_ai']:.3f}")
    print(f"  validity, low-subst. task     : {c['validity_low_substitutability_task']:.3f}")
    print("DETECTION TRAP")
    print(f"  base-rate substitution        : {d['base_rate_substitution']:.3f}")
    print(f"  naive TPR / FPR               : {d['tpr_naive']:.2f} / {d['fpr']:.2f}")
    print(f"  realistic precision (70% evade): {d['realistic_precision']:.3f}")
    print(f"  innocents accused per catch   : {d['realistic_innocents_per_catch']:.2f}")
    print(f"  share of flags that are innocent: {d['share_of_flags_that_are_innocent']:.3f}")
    print("PROOF-OF-AGENCY FRONTIER")
    print(f"  validity no -> full verify     : {a['validity_no_verification']:.3f} -> {a['validity_full_verification']:.3f}")
    print(f"  knee sampling rate            : {a['knee_sampling_rate']:.3f}")
    print(f"  knee validity                 : {a['knee_validity']:.3f}")
    print(f"  knee workload vs secure-all   : {a['knee_workload_vs_secure_all']:.3f}")
    print(f"  targeted vs random at {a['budget_for_targeted_vs_random']:.2f}    : "
          f"{a['validity_targeted_at_budget']:.3f} vs {a['validity_random_at_budget']:.3f}")


if __name__ == "__main__":
    main()
