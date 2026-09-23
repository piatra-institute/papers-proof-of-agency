"""Model for *From Proof of Output to Proof of Agency*.

Every number cited in the paper's modelled sections is a key in the dict this
module returns. The population is drawn under a fixed seed (SEED), so the run is
reproducible to the last digit.

The frame. An institution wants to measure a student's latent competence c from
an observed artifact (an essay, a problem set, a program). Before generative AI
the artifact was a high-fidelity channel: its quality tracked c. AI inserts a
second source of artifact quality that is independent of c, so a student can
submit a high-quality artifact whether or not they are competent, and the
inference "good artifact, therefore competent" breaks. The artifact's validity
as a measure of competence is the correlation between the institution's recorded
estimate and the true c. Three studies follow.

  collapse   : validity falls as AI capability and task substitutability rise,
               because more students rationally substitute and the artifact stops
               tracking competence (H1).
  detection  : flagging artifacts as AI-written is dominated, because under
               realistic detector accuracy and cheap evasion the posterior that a
               flagged student actually substituted is low, so enforcement
               manufactures false accusations rather than catching cheats (H2).
  agency     : a verification probe (a short viva, a request to modify or explain)
               is a second channel that measures agency rather than output, and
               sampling it on a fraction of students restores validity through
               deterrence at a fraction of the cost of securing every artifact
               (H3, H5).

Magnitudes are illustrative; they are not estimates for any course or detector.
"""
from __future__ import annotations

import numpy as np

SEED = 80240
N = 8000

# --- field / incentive parameters ------------------------------------------
REWARD = 1.0           # credential reward weight on the artifact score
LEARN = 0.70           # intrinsic value a student places on actually learning
Q_AI = 0.92            # raw artifact quality generative AI can produce
SUBST = 0.85           # task substitutability (how much AI can stand in, 0..1)
VIVA_PENALTY = 1.2     # cost of failing a verification probe (lost credential etc.)
VIVA_TIME = 5.0        # minutes per verification probe
SECURE_TIME = 25.0     # minutes to securely assess one artifact the old way
NOISE = 0.07           # measurement noise on an honest artifact
# A separately stated, moderate prevalence of deliberate substitution used for
# the detection study. The detection trap is sharpest where there is an honest
# majority to falsely accuse, so it is not the (higher) rate of the collapse
# scenario; surveys put deliberate AI substitution in a moderate range.
DETECT_BASE_RATE = 0.30


def make_population(seed: int = SEED, n: int = N) -> dict:
    rng = np.random.default_rng(seed)
    c = rng.beta(2.0, 2.0, n)              # latent competence
    motiv = rng.beta(2.0, 2.0, n)         # intrinsic motivation to do the work
    noise = rng.normal(0.0, NOISE, n)
    return dict(c=c, motiv=motiv, noise=noise, rng=rng)


def _substitute(pop: dict, q: float, s: float, phi: float,
                reward: float = REWARD, learn: float = LEARN,
                penalty: float = VIVA_PENALTY) -> np.ndarray:
    """Rational substitution decision per student.

    The substituted artifact scores c + s*(q-c): a fully substitutable task lets
    AI lift a weak student to q, a non-substitutable one barely helps. Substitute
    when the reward gain beats the deterrent (a sampled viva the substituter
    fails) plus the foregone learning.
    """
    gain = reward * np.maximum(s * (q - pop["c"]), 0.0)      # artifact-score lift
    deterrent = phi * penalty                                # expected viva cost
    foregone = learn * pop["motiv"]                          # value of learning
    return gain - deterrent - foregone > 0.0


def _recorded_estimate(pop: dict, substituted: np.ndarray, q: float, s: float,
                       phi: float) -> np.ndarray:
    """The institution's recorded competence estimate per student.

    Unsampled students are scored by their artifact: honest -> c+noise,
    substituted -> c + s*(q-c). Sampled students (fraction phi) are scored by the
    viva, which measures agency and so recovers c for everyone, exposing the
    substituters.
    """
    artifact = np.where(substituted,
                        pop["c"] + s * (q - pop["c"]),
                        pop["c"] + pop["noise"])
    sampled = pop["rng"].random(len(pop["c"])) < phi
    viva = pop["c"] + 0.5 * pop["noise"]                     # agency probe ~ c
    return np.where(sampled, viva, artifact), sampled


def _validity(pop: dict, q: float, s: float, phi: float) -> dict:
    sub = _substitute(pop, q, s, phi)
    est, sampled = _recorded_estimate(pop, sub, q, s, phi)
    validity = float(np.corrcoef(est, pop["c"])[0, 1])
    return {"validity": validity, "substitution_rate": float(sub.mean()),
            "sampled_rate": float(sampled.mean())}


# ---------------------------------------------------------------------------
# Study 1: artifact collapse. Sweep AI capability and task substitutability with
# no verification; watch validity fall as substitution rises.
# ---------------------------------------------------------------------------
def collapse() -> dict:
    pop = make_population()
    qs = np.linspace(0.5, 0.98, 25)
    by_capability = []
    for q in qs:
        r = _validity(pop, float(q), SUBST, 0.0)
        by_capability.append({"ai_capability": float(q), **r})
    ss = np.linspace(0.0, 1.0, 26)
    by_substitutability = []
    for s in ss:
        r = _validity(pop, Q_AI, float(s), 0.0)
        by_substitutability.append({"substitutability": float(s), **r})

    # validity at phi = 0 is deterministic in s (no sampling draw matters), so
    # the s at which validity crosses 0.5 is found by bisection rather than read
    # off the 0.04 grid.
    def v_of_s(sv: float) -> float:
        return _validity(pop, Q_AI, sv, 0.0)["validity"]
    grid_cross = next(r["substitutability"] for r in by_substitutability if r["validity"] < 0.5)
    lo, hi = grid_cross - (ss[1] - ss[0]), grid_cross
    for _ in range(50):
        mid = 0.5 * (lo + hi)
        if v_of_s(mid) >= 0.5:
            lo = mid
        else:
            hi = mid
    half_cross = 0.5 * (lo + hi)

    pre_ai = _validity(pop, 0.5, SUBST, 0.0)        # weak AI: artifact still valid
    post_ai = _validity(pop, Q_AI, SUBST, 0.0)      # strong AI, substitutable task
    secure = _validity(pop, Q_AI, 0.15, 0.0)        # low-substitutability task survives
    return {
        "by_capability": by_capability,
        "by_substitutability": by_substitutability,
        "validity_weak_ai": pre_ai["validity"],
        "validity_strong_ai": post_ai["validity"],
        "substitution_strong_ai": post_ai["substitution_rate"],
        "validity_low_substitutability_task": secure["validity"],
        "collapse_drop": pre_ai["validity"] - post_ai["validity"],
        "half_validity_substitutability_grid": float(grid_cross),
        "half_validity_substitutability_exact": float(half_cross),
        "honest_artifact_validity": float(np.corrcoef(pop["c"] + pop["noise"], pop["c"])[0, 1]),
    }


# ---------------------------------------------------------------------------
# Study 2: the detection trap. A detector flags artifacts as AI-written with a
# true-positive rate that erodes under evasion and a fixed false-positive rate.
# Compute the posterior that a flagged student substituted, and the count of
# innocents accused per cheat caught.
# ---------------------------------------------------------------------------
def detection() -> dict:
    base_rate = DETECT_BASE_RATE                                    # moderate prevalence

    def precision(tpr, fpr, b):
        flagged = b * tpr + (1 - b) * fpr
        return (b * tpr / flagged) if flagged > 0 else 0.0, flagged

    # evasion lowers the effective true-positive rate (paraphrasers, humanizers);
    # the false-positive rate on honest work stays put
    fpr = 0.08
    tpr0 = 0.85
    evasion = np.linspace(0.0, 0.9, 19)
    by_evasion = []
    for e in evasion:
        tpr = tpr0 * (1 - e)
        prec, flagged = precision(tpr, fpr, base_rate)
        caught = base_rate * tpr
        false_acc = (1 - base_rate) * fpr
        by_evasion.append({
            "evasion": float(e), "effective_tpr": float(tpr),
            "precision": float(prec),
            "innocents_accused_per_cheat_caught": float(false_acc / caught) if caught > 0 else None,
            "false_accusation_rate_among_honest": float(fpr),
        })
    # a realistic operating point: motivated cheats evade ~70%
    tpr_real = tpr0 * (1 - 0.7)
    prec_real, flagged_real = precision(tpr_real, fpr, base_rate)
    caught_real = base_rate * tpr_real
    false_real = (1 - base_rate) * fpr
    # adjudication cost: every flag must be reviewed; harm if false accusation
    # evasion at which precision falls to one half: b*tpr = (1-b)*fpr
    coin_flip_evasion = 1.0 - (1 - base_rate) * fpr / base_rate / tpr0
    return {
        "coin_flip_evasion_exact": float(coin_flip_evasion),
        "base_rate_substitution": base_rate,
        "fpr": fpr, "tpr_naive": tpr0,
        "by_evasion": by_evasion,
        "realistic_evasion": 0.7,
        "realistic_effective_tpr": float(tpr_real),
        "realistic_precision": float(prec_real),
        "realistic_innocents_per_catch": float(false_real / caught_real),
        "realistic_flag_rate": float(flagged_real),
        "share_of_flags_that_are_innocent": float(1 - prec_real),
    }


# ---------------------------------------------------------------------------
# Study 3: the proof-of-agency frontier. Sampling the verification probe deters
# substitution and directly recovers competence for the sampled, restoring
# validity at a fraction of the cost of securing every artifact. Random vs
# targeted (verify where the artifact most exceeds prior-competence).
# ---------------------------------------------------------------------------
def agency() -> dict:
    pop = make_population()
    phis = np.linspace(0.0, 1.0, 41)
    frontier = []
    for phi in phis:
        r = _validity(pop, Q_AI, SUBST, float(phi))
        # workload as a fraction of securing every artifact the old way
        workload = phi * VIVA_TIME / SECURE_TIME
        frontier.append({"sampling_rate": float(phi), "validity": r["validity"],
                         "substitution_rate": r["substitution_rate"],
                         "workload_vs_secure_all": float(workload)})
    base = frontier[0]["validity"]
    full = frontier[-1]["validity"]
    # the knee: smallest sampling rate that lifts validity to an absolute 0.80,
    # roughly the level of an unaided pre-AI artifact
    target = 0.80
    knee = next((f for f in frontier if f["validity"] >= target), frontier[-1])

    # Fine knee. The 0.025 grid above reports the first grid rate reaching 0.80,
    # and each grid point draws a fresh sampling mask. Here the mask uses common
    # random numbers (one fixed uniform per student, separate seed) and the rate
    # is scanned in steps of 0.0005, so the knee is resolved to that step.
    u = np.random.default_rng(SEED + 1).random(len(pop["c"]))

    def v_crn(ph: float) -> tuple:
        sub_ = _substitute(pop, Q_AI, SUBST, ph)
        art_ = np.where(sub_, pop["c"] + SUBST * (Q_AI - pop["c"]), pop["c"] + pop["noise"])
        est_ = np.where(u < ph, pop["c"] + 0.5 * pop["noise"], art_)
        return float(np.corrcoef(est_, pop["c"])[0, 1]), float(sub_.mean())
    fine = np.arange(0.20, 0.45, 0.0005)
    knee_fine = next(ph for ph in fine if v_crn(float(ph))[0] >= target)
    kv_fine, ks_fine = v_crn(float(knee_fine))

    # targeted verification: spend the same budget but probe the suspicious cases
    # (artifact far above a noisy prior estimate of competence). Compare validity
    # at a fixed sampling budget.
    budget = 0.25
    sub = _substitute(pop, Q_AI, SUBST, budget)        # deterrence at this budget
    artifact = np.where(sub, pop["c"] + SUBST * (Q_AI - pop["c"]),
                        pop["c"] + pop["noise"])
    prior = pop["c"] + pop["rng"].normal(0, 0.18, len(pop["c"]))   # noisy history
    suspicion = artifact - prior
    n_probe = int(budget * len(pop["c"]))
    targeted_idx = np.argsort(-suspicion)[:n_probe]
    est_t = artifact.copy()
    est_t[targeted_idx] = pop["c"][targeted_idx] + 0.5 * pop["noise"][targeted_idx]
    validity_targeted = float(np.corrcoef(est_t, pop["c"])[0, 1])
    validity_random = _validity(pop, Q_AI, SUBST, budget)["validity"]

    return {
        "frontier": frontier,
        "validity_no_verification": base,
        "validity_full_verification": full,
        "knee_sampling_rate": knee["sampling_rate"],
        "knee_validity": knee["validity"],
        "knee_workload_vs_secure_all": knee["workload_vs_secure_all"],
        "knee_workload_vs_secure_all_pct": round(knee["workload_vs_secure_all"] * 100, 1),
        "knee_substitution_rate": knee["substitution_rate"],
        "knee_sampling_rate_fine": float(knee_fine),
        "knee_validity_fine": kv_fine,
        "knee_substitution_rate_fine": ks_fine,
        "knee_workload_vs_secure_all_fine": float(knee_fine * VIVA_TIME / SECURE_TIME),
        "budget_for_targeted_vs_random": budget,
        "validity_random_at_budget": validity_random,
        "validity_targeted_at_budget": validity_targeted,
        "targeted_advantage": validity_targeted - validity_random,
    }


# ---------------------------------------------------------------------------
def run() -> dict:
    return {
        "params": {
            "n": N, "reward": REWARD, "learn": LEARN, "q_ai": Q_AI,
            "substitutability": SUBST, "viva_penalty": VIVA_PENALTY,
            "viva_time": VIVA_TIME, "secure_time": SECURE_TIME,
            "noise": NOISE, "seed": SEED,
        },
        "collapse": collapse(),
        "detection": detection(),
        "agency": agency(),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(run(), indent=2)[:3000])
