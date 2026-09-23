# From Proof of Output to Proof of Agency

Educational Assessment After Generative AI.

Generative AI broke an inference on which educational assessment depends. Take-home essays, problem sets and coding assignments are proxies from which institutions infer a student's competence, and a good artifact can now be produced without that competence, so the problem concerns validity and attribution more than rule-breaking. We model the artifact as a measurement channel from latent competence to an observed score, with substitution by AI as a rational choice, over 8,000 simulated students. Validity, the correlation between recorded score and true competence, falls from 0.90 under weak AI to 0.09 under strong AI on a substitutable task, and crosses one half at a task substitutability of 0.66; low-substitutability assessment such as supervised examination retains a validity of 0.95. Detection cannot restore the channel: with a prevalence of deliberate substitution of 0.30, a false-positive rate of 0.08 and substituters evading 70 percent of the time, a flagged student has substituted with probability 0.58, and precision falls below one half once evasion exceeds 0.78. A verification probe (a short viva or a request to explain or modify the work) measures agency directly and also deters substitution; sampling it on 32 percent of students restores validity to 0.80 at 6.5 percent of the cost of securely assessing every artifact, and at a 25 percent budget targeting probes at suspicious score gaps yields a validity of 0.95 against 0.66 for random sampling. The collapse follows from substitutability regardless of teaching quality, although assignment design sets substitutability. Oral verification carries equity costs for anxious, neurodivergent and non-native students.

## Build

```bash
uv run build.py          # -> paper/PAPER.pdf  (vendored canonical recipe)
```

Requires `pandoc` and `xelatex` on PATH. From the workspace you can also run `papers build proof-of-agency`.

Part of [piatra-papers](https://github.com/piatra-institute). See the workspace docs for the research and writing pipelines.
