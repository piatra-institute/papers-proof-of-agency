"""Figures for *From Proof of Output to Proof of Agency*. Each reads the results
dict and writes one PNG. No new computation; every plotted value is a results key.
"""
from __future__ import annotations

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def plot_collapse(results: dict, path: str) -> None:
    c = results["collapse"]
    qs = [r["ai_capability"] for r in c["by_capability"]]
    vq = [r["validity"] for r in c["by_capability"]]
    sq = [r["substitution_rate"] for r in c["by_capability"]]
    ss = [r["substitutability"] for r in c["by_substitutability"]]
    vs = [r["validity"] for r in c["by_substitutability"]]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.5, 3.8))
    ax1.plot(qs, vq, color="#2166ac", label="artifact validity")
    ax1.plot(qs, sq, color="#b2182b", ls="--", label="substitution rate")
    ax1.set_xlabel("AI capability $q$")
    ax1.set_ylabel("share")
    ax1.set_title("Validity and substitution against AI capability ($s$ = 0.85)", fontsize=9)
    ax1.legend(fontsize=8)
    ax2.plot(ss, vs, color="#2166ac")
    ax2.axhline(0.5, ls=":", color="#888")
    ax2.axvline(c["half_validity_substitutability_exact"], ls="--", color="#b2182b",
                label=f"validity 0.5 at $s$ = {c['half_validity_substitutability_exact']:.2f}")
    ax2.legend(fontsize=8)
    ax2.set_xlabel("task substitutability $s$")
    ax2.set_ylabel("artifact validity")
    ax2.set_title("Validity against task substitutability ($q$ = 0.92)", fontsize=9)
    fig.tight_layout(); fig.savefig(path, dpi=150); plt.close(fig)


def plot_detection(results: dict, path: str) -> None:
    d = results["detection"]
    ev = [r["evasion"] for r in d["by_evasion"]]
    prec = [r["precision"] for r in d["by_evasion"]]
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(ev, prec, color="#b2182b")
    ax.axhline(0.5, ls=":", color="#888", label="coin flip")
    ax.axvline(d["realistic_evasion"], ls="--", color="#444",
               label=f"realistic evasion: precision {d['realistic_precision']:.2f}")
    ax.set_ylim(0, 1)
    ax.set_xlabel("evasion rate among substituters")
    ax.set_ylabel("precision: P(substituted | flagged)")
    ax.axvline(d["coin_flip_evasion_exact"], ls=":", color="#b2182b",
               label=f"precision 0.5 at evasion {d['coin_flip_evasion_exact']:.2f}")
    ax.set_title("Precision of a detector flag against evasion (prevalence 0.30)")
    ax.legend(fontsize=8)
    fig.tight_layout(); fig.savefig(path, dpi=150); plt.close(fig)


def plot_agency(results: dict, path: str) -> None:
    a = results["agency"]
    phi = [r["sampling_rate"] for r in a["frontier"]]
    val = [r["validity"] for r in a["frontier"]]
    work = [r["workload_vs_secure_all"] for r in a["frontier"]]
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(phi, val, color="#2166ac", label="validity restored")
    ax.plot(phi, work, color="#1a9850", ls="--", label="workload vs secure-all")
    ax.axvline(a["knee_sampling_rate_fine"], ls=":", color="#b2182b",
               label=f"validity 0.80 at $\\phi$ = {a['knee_sampling_rate_fine']:.3f} "
                     f"(workload {100 * a['knee_workload_vs_secure_all_fine']:.1f}%)")
    ax.set_xlabel("verification sampling rate $\\phi$")
    ax.set_ylabel("share")
    ax.set_title("Validity and workload against verification sampling rate")
    ax.legend(fontsize=8)
    fig.tight_layout(); fig.savefig(path, dpi=150); plt.close(fig)
