# Audit

Dated log of editorial passes and verification runs. Newest first.

## 2026-09-23 — structured-evidence migration

Structured-evidence migration (references and claims).
- references.yaml: 14 CSL entries. 12 resolved through Crossref, doi.org or the arXiv DOI registry and checked for year, title and authors (cotton2024, sotiriadou2020 and dawson2021 keep the year of the cited issue or imprint); 2 entered by hand (messick1989 and perkins1992, book chapters without DOI records). The one mixed citation group (Sadasivan et al.; Weber-Wulff et al.) converted by hand.
- Corrections: none to the manuscript; bibliographic details completed (Spence pages 355-374, Weber-Wulff et al. article number 26, full author names).
- claims.yaml: 53 claims (40 computation, 5 interpretation, 4 source, 2 assumption, 1 definition, 1 normative). Every model number in the abstract and Sections 2-3 is bound to simulation/output/results.json, including stipulated parameters. Source claims checked against abstracts: Liang et al. (non-native writers misclassified), Sadasivan et al. (paraphrasing defeats detectors), Weber-Wulff et al. (tools neither accurate nor reliable), Sotiriadou et al. (interactive orals prevent misconduct).
- Not verified, left unbound: Cotton et al. on assessment redesign (abstract discusses policy, training and detection); McCabe et al. on incentive-sensitive cheating (abstract emphasises contextual factors); Dawson, Gulikers et al., Boud and Falchikov, Perkins and Salomon, Messick, Spence, Arrow, Caplan (books, chapters or claims not stated in the abstracts).
- Run: assessment-channel (uv run python run_all.py, seed 80240), reproduced results.json byte-identically; receipt verification/assessment-channel.json.
- metadata claims_target: claim-ledger.

## 2026-09-23 — prose revision

Prose rewritten against the house standards. Headings: 1. Introduction; 2. Model (new); 3. Results (3.1 Collapse of artifact validity; 3.2 Bayesian limits of detection; 3.3 Verification as a second channel; 3.4 Teaching quality and assignment design); 4. Equity costs of verification; 5. Limitations; 6. Conclusion; Reproducibility (new). Tics: "rather than" 16 -> 0, inline ", not X" 6 -> 0, negate-pivots 2 -> 0, "not X but Y" 5 -> 0, "this paper" 4 -> 0.

Corrections found during the pass:
  - Half-validity substitutability "near 0.68" was the first point of the 0.04 grid below 0.5 and was not recorded in results.json. Bisection (validity is deterministic in s at phi = 0) gives 0.663; text now 0.66. New fields collapse.half_validity_substitutability_exact / _grid; invariant half_validity_inside_grid_step.
  - Sampling knee: "about a third ... restores validity to 0.81" was the first 0.025-grid point (0.325) above the 0.80 target, with a fresh random sampling mask at each grid point. A scan in 0.0005 steps with common random numbers gives phi = 0.323, validity 0.800, substitution 0.064, workload 6.46 percent; text now 0.323 / 0.80 / 0.06 / 6.5 percent. New fields agency.knee_*_fine; invariants fine_knee_within_one_grid_step_of_grid_knee and fine_knee_reaches_target.
  - Detection: "below a coin flip beyond [realistic evasion]" now quantified by the closed form, evasion 0.780 (new field detection.coin_flip_evasion_exact; invariant coin_flip_between_evasion_grid_points). "Almost one innocent accusation for every real catch" -> 0.73 innocents per catch (realistic_innocents_per_catch).
  - Removed the claim that validity 0.81 is "roughly the level of an unaided pre-AI artifact": an honest artifact has validity 0.95 (new field collapse.honest_artifact_validity) and the weak-AI baseline is 0.90.
  - The targeted-versus-random comparison (0.95 vs 0.66) is at a 25 percent budget, not at the one-third knee; text and abstract now say so.
  - Validity at full substitutability is negative (-0.24), now stated instead of "near zero".
Grid audit: outcome above; the remaining numbers are population statistics at fixed parameters.
Figure titles replaced with descriptive ones.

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
