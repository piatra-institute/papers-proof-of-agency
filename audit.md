# Audit

Dated log of editorial passes and verification runs. Newest first.

## 2026-06-20 — Initial implementation from seed chat
Scope: full paper built from `chats/chat.md` (deep-research on the collapse of artifact-based assessment under generative AI) through the PIATRA pipeline.
Decision: ships a simulation in a NEW frame for the corpus — information theory + Bayesian signal detection + sampling deterrence — to keep the set from sounding like one instrument (distinct from the identification, dynamical-system, genealogy, and agent-based papers).
Changes:
  - Took the seed's central reframing (AI broke the inference "good artifact => competent", an assessment-validity/attribution crisis not a cheating problem) and modelled the artifact as a measurement channel from latent competence to a recorded score.
  - Three computable results mapping to the seed's hypotheses: (1) COLLAPSE (H1) — validity falls 0.90 -> ~0.09 as AI capability and substitutability rise; governed by substitutability (crosses 0.5 near s=0.68); low-substitutability supervised/practical tasks survive at ~0.95; (2) DETECTION TRAP (H2) — a Bayesian base-rate/evasion result: at moderate prevalence (0.30) and realistic evasion, precision (posterior that a flagged student substituted) is ~0.58, below a coin flip beyond, ~42% of flags innocent; detection is structurally dominated, not immature; (3) PROOF-OF-AGENCY FRONTIER (H3/H5) — a verification probe measures agency not output (a second channel substitution can't fake) and DETERS, so sampling ~1/3 restores validity to 0.81 at 6.5% of secure-all cost; targeted verification reaches 0.95 vs 0.66 random at equal budget.
  - Teacher-quality separation (H4): the collapse is a structural property of substitutability independent of teaching quality, so the "teachers are bad" reduction is wrong about cause; but assignment design sets substitutability, so design (not charisma) is the lever — right that bad design amplifies, wrong that it's incompetence.
  - Folded the equity costs honestly (oral probes favor fluent/confident; surveillance risk; resource-bound at scale) per the seed's task 7, with the model's sampling/targeting as partial mitigation. Closes on "what AI made expensive is what the artifact was always a proxy for" — not a formula.
  - Key decoupling: the detection base rate (0.30) is stated separately from the collapse substitution rate (~0.50), because the detection trap is sharpest where there is an honest majority to falsely accuse; conflating them initially produced a high-precision detector (wrong direction).
  - Built simulation/ (numpy + matplotlib, uv): analyses.py (3 studies), figures.py (3 figures), run_all.py. Seeded population (8,000); reproducible to the last digit.
  - Calibration: raised LEARN (intrinsic motivation) to bring substitution to ~0.50 and the agency knee down to ~0.33; changed the knee to an absolute validity target (0.80); added a percent key so the 6.5% workload figure audits.
  - Wrote PAPER.md (7 sections, distinctive titles, objections/equity folded), metadata.yaml, brief/research/sources, README.
  - 14-source bibliography, all engaged in-text, verified against the real literature (Messick; Sadasivan; Liang; Weber-Wulff; Dawson; Gulikers; Boud & Falchikov; Perkins & Salomon; Sotiriadou; McCabe; Cotton; Spence; Arrow; Caplan). 0 confabulated (refs MISSING = 0). Reddit used only as qualitative context per the seed; no prevalence claim drawn from it.
Verification:
  - voice: 0 errors (reworded a numbered-observation pattern; thinned the over-used "honest" from 14 to ~12, mostly domain-necessary honest-vs-substituted; thinned "exactly"), 13 review-candidate warns.
  - refs: 0 missing, 0 unused (14 in-text keys, 14 bib entries).
  - claims: 13 prose decimals, 0 without a matching results.json value (added knee_workload_pct so 6.5 audits).
  - build: 9 pages, 0 missing-character warnings.
  - check => PASS
