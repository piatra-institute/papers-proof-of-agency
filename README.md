# proof-of-agency

Generative AI did not create a cheating problem; it broke the inference "good artifact, therefore competent student." This paper models the educational artifact as a measurement channel from a student's latent competence to a recorded score and asks three computable questions. When does the proxy collapse? Validity falls from ~0.90 to near zero as AI capability and task substitutability rise, governed by substitutability (low-substitutability supervised/practical tasks survive). Can detection save it? No, for a Bayesian reason: under realistic evasion the posterior that a flagged student substituted is barely above a coin flip, so enforcement manufactures false accusations rather than deterrence. What restores trust? A verification probe (a short viva, a request to modify or explain) measures agency not output, a second channel substitution cannot fake; because it deters, sampling it on ~1/3 of students restores validity at ~6.5% of the cost of securing every artifact, and targeting beats random. The crisis is structural, not teacher incompetence, though poor assignment design accelerates it; the shift is from proving an output to proving agency. Ships a runnable simulation whose output carries every modelled number.

## Build

```bash
uv run build.py          # -> paper/PAPER.pdf  (vendored canonical recipe)
```

Requires `pandoc` and `xelatex` on PATH. From the workspace you can also run
`papers build proof-of-agency`.

Part of [piatra-papers](https://github.com/piatra-institute). See the workspace
docs for the research and writing pipelines.
