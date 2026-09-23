---
title: |
  From Proof of Output to Proof of Agency:\
  Educational Assessment After Generative AI
author: PIATRA . INSTITUTE
date: June 2026
---

## Abstract

Generative AI broke an inference on which educational assessment depends. Take-home essays, problem sets and coding assignments are proxies from which institutions infer a student's competence, and a good artifact can now be produced without that competence, so the problem concerns validity and attribution more than rule-breaking. We model the artifact as a measurement channel from latent competence to an observed score, with substitution by AI as a rational choice, over 8,000 simulated students. Validity, the correlation between recorded score and true competence, falls from 0.90 under weak AI to 0.09 under strong AI on a substitutable task, and crosses one half at a task substitutability of 0.66; low-substitutability assessment such as supervised examination retains a validity of 0.95. Detection cannot restore the channel: with a prevalence of deliberate substitution of 0.30, a false-positive rate of 0.08 and substituters evading 70 percent of the time, a flagged student has substituted with probability 0.58, and precision falls below one half once evasion exceeds 0.78. A verification probe (a short viva or a request to explain or modify the work) measures agency directly and also deters substitution; sampling it on 32 percent of students restores validity to 0.80 at 6.5 percent of the cost of securely assessing every artifact, and at a 25 percent budget targeting probes at suspicious score gaps yields a validity of 0.95 against 0.66 for random sampling. The collapse follows from substitutability regardless of teaching quality, although assignment design sets substitutability. Oral verification carries equity costs for anxious, neurodivergent and non-native students.

## 1. Introduction

Public discussion treats generative AI in education as a cheating problem, and the framing has directed effort toward enforcement. Cheating is an old offence against a rule. Generative AI did something different: it broke an inference on which grading depends. A take-home essay, a problem set, a program or a lab report is evidence from which a grader infers something unobservable, the student's competence, by reasoning backward from the quality of the artifact. The inference runs: this artifact is good, good artifacts are hard to produce without competence, therefore the student is competent. AI removes the middle premise. A good artifact is no longer hard to produce without competence, and the link from artifact to competence is cut.

The reframing identifies which repairs can work. The failure is a loss of validity in the technical sense, validity being the degree to which evidence supports the interpretation placed on a score (Messick, 1989). An essay can be excellent and still tell a grader little about what its author can do, because the score no longer correlates with the competence the grader means to certify. Detection, the response suggested by the cheating frame, addresses neither attribution nor validity; early integrity-focused accounts of the arrival of ChatGPT already recognized that assessment itself required redesign (Cotton, Cotton and Shipway, 2024).

We treat the artifact as a measurement channel and ask three questions of a model of it. The first is when the channel collapses; it collapses as a function of task substitutability, which makes task redesign the primary remedy. The second is whether detection can repair the channel; it cannot, for a Bayesian reason that better detectors would not remove. The third is what does repair it: a second channel that measures agency, which a small and well-aimed sample of probes can supply at a fraction of the assumed cost.

## 2. Model

A student has latent competence $c$, the quantity the institution wants to measure, drawn from a Beta(2, 2) distribution over a population of 8,000 students. An honest artifact scores $c$ plus measurement noise of standard deviation 0.07. A substituted artifact, produced with AI, scores $c + s(q - c)$, where $q$ is the quality AI can reach and $s$ is the task's substitutability, the degree to which the tool can stand in for the student. On a fully substitutable task ($s$ near one) the substituted artifact scores near $q$ regardless of $c$, and the weakest student submits the strongest work; on a non-substitutable task ($s$ near zero) AI cannot help and the artifact still measures the student.

Each student substitutes when the reward gain from a higher score exceeds the value of the learning forgone plus the expected cost of failing a verification probe. The learning value is 0.7 times an individual motivation drawn from Beta(2, 2), and a failed probe costs 1.2. Cheating has long been understood as an incentive-sensitive decision shaped by opportunity and perceived risk (McCabe, Treviño and Butterfield, 2001). Because the score lift $s(q - c)$ is largest for the least competent students, substitution concentrates where the artifact most needs to discriminate. A verification probe sampled at rate $\phi$ records the sampled student's competence with half the artifact noise; its cost is 5 minutes per probe against 25 minutes to assess one artifact securely. Validity is the correlation between the recorded score and $c$. All magnitudes are illustrative.

## 3. Results

### 3.1 Collapse of artifact validity

With no verification, validity falls from 0.90 when AI is weak ($q = 0.5$) to 0.09 when AI is strong ($q = 0.92$) on a task of substitutability 0.85, and half the class substitutes (Figure 1, left). When the low-competence half of a class submits AI work scoring near the top, a grader ranking students by their essays ranks them largely by the decision to substitute.

![Left: artifact validity (correlation between recorded score and true competence) and substitution rate against AI capability $q$ on a task of substitutability 0.85; validity falls from 0.90 to 0.09 at $q = 0.92$ as substitution rises to one half, concentrated among the least competent students. Right: validity against task substitutability $s$ at $q = 0.92$; validity crosses 0.5 at $s = 0.66$, remains near 0.95 for low-substitutability tasks, and becomes negative as $s$ approaches 1.](../simulation/output/figures/collapse.png){width=100%}

The collapse depends on substitutability (Figure 1, right). Validity crosses one half at $s = 0.66$ (located by bisection; the 0.04 grid places it at 0.68) and becomes negative, $-0.24$, at full substitutability, where the weakest students submit the highest-scoring work. Unsupervised essays, take-home problem sets and overnight coding assignments lie at high substitutability and lose most of their validity. Supervised written examinations, laboratory practicals, studio critiques and live defences lie at low substitutability; at $s = 0.15$ validity remains 0.95, close to that of an honest artifact, because AI cannot substitute for the student during the task. The return to in-class, device-free assessment is therefore consistent with the model: those formats have low substitutability, and their channel remains intact.

### 3.2 Bayesian limits of detection

A market of AI-text detectors developed to repair the artifact channel by identifying substituted work. Its limits follow from base rates. A detector has a true-positive rate, the share of substituted artifacts it flags, and a false-positive rate, the share of honest artifacts it flags in error. The false-positive rate applies to the honest majority, and it falls unevenly: non-native English writers are flagged far more often (Liang, Yuksekgonul, Mao, Wu and Zou, 2023). The true-positive rate erodes because substituted text can be paraphrased, re-prompted and passed through humanizing tools at little cost, and text from a determined substituter is hard to detect at all (Sadasivan, Kumar, Balasubramanian, Wang and Feizi, 2023; Weber-Wulff, Anohina-Naumeca, Bjelobaba et al., 2023).

At a prevalence of deliberate substitution of 0.30, a detector with a true-positive rate of 0.85 and a false-positive rate of 0.08 has a precision of 0.82. If substituters evade 70 percent of the time, the effective true-positive rate falls to 0.255, and the probability that a flagged student substituted falls to 0.58. At that operating point 42 percent of accusations fall on honest students, 0.73 innocent students are accused for each substituter caught, and precision drops below one half once evasion exceeds 0.78 (Figure 2). The detector catches mainly the substituters who did not attempt evasion. The costs are asymmetric: a missed substitution reduces validity slightly, whereas a false accusation imposes serious harm on an innocent student and an adjudication cost on the institution.

![Precision of a detector flag, the probability that a flagged student substituted, against the evasion rate among substituters, at a prevalence of 0.30, a naive true-positive rate of 0.85 and a false-positive rate of 0.08. Precision falls from 0.82 to 0.58 at an evasion rate of 0.7 (dashed) and below 0.5 beyond an evasion rate of 0.78 (dotted).](../simulation/output/figures/detection.png){width=80%}

The limitation is structural. A modest prevalence, an erodable true-positive rate and a fixed false-positive rate on a large honest majority together ensure that flags are frequently wrong when substitution is motivated enough to matter. Institutions that have withdrawn their detectors reached the same conclusion empirically, and improved detectors would not change the arithmetic while evasion remains cheap.

### 3.3 Verification as a second channel

Since inspection cannot repair the artifact channel, the repair must come from a second, independent channel. The candidate is old and was largely abandoned for reasons of cost: the viva, the oral defence, or a request to explain a step, reproduce a result, modify the work under a new constraint or solve a near-transfer variant on the spot. Each asks whether the student can do what a competent author of the artifact could do, which a substituter cannot fake. In measurement terms the probe is a channel nearly independent of the artifact, and it supplies the information the artifact lost. Securing assessment in a digital setting depends on moving from inspection of products to observation of process and agency (Dawson, 2021); authentic assessment has been argued to protect integrity and develop the capabilities employers value (Sotiriadou, Logan, Daly and Guest, 2020); and the case for authentic and transfer-oriented assessment on learning grounds is decades old (Gulikers, Bastiaens and Kirschner, 2004; Boud and Falchikov, 2006; Perkins and Salomon, 1992).

The model shows that the cost of oral verification has been overestimated, for two reasons: verification need not be universal, and it deters. A student deciding whether to substitute weighs the chance of a probe they would fail, so sampling changes the decision as well as the measurement. The smallest sampling rate that restores validity to 0.80 is $\phi = 0.323$ (a scan in steps of 0.0005 with a fixed sampling mask; the 0.025 grid gives 0.325 and a validity of 0.81), at which substitution falls from 0.50 to 0.06 (Figure 3). Deterrence accounts for most of the gain, and direct measurement of the sampled students for the rest. A five-minute probe sampled on 32 percent of a class costs 6.5 percent of the time needed to assess every artifact securely.

![Validity (blue) and educator workload as a fraction of securely assessing every artifact (green, dashed) against the verification sampling rate $\phi$. Validity reaches 0.80 at $\phi = 0.323$ (dotted), for 6.5 percent of the cost of securing every artifact; full verification yields 0.99.](../simulation/output/figures/agency.png){width=80%}

Sampling can also be targeted. A substituted artifact tends to score far above what a student's prior record predicts, so the gap between artifact score and a noisy prior estimate of competence indicates where to spend probes. With a budget of probes for 25 percent of students, targeting the largest gaps yields a validity of 0.95, against 0.66 for random sampling, because the probes fall where artifact and student diverge most. The resulting design retains artifacts, which remain useful for learning, and adds a sampled, partly targeted layer of short agency probes.

### 3.4 Teaching quality and assignment design

A prominent account attributes the crisis to teachers: students disengage and outsource to AI because many instructors explain less well than polished online videos, and their assignments are poorly designed. The model separates this claim into two parts. The collapse in Section 3.1 is a property of the channel, set by substitutability and AI capability, and it occurs regardless of teaching quality; an excellent lecturer who sets an unsupervised, highly substitutable essay sees its validity fall as far as a poor lecturer does, because teaching quality and authentication are different variables. The attribution of the crisis to teacher incompetence is therefore mistaken about its cause.

The second part is correct and narrow. Assignment design sets substitutability, so an instructor who sets highly substitutable work accelerates the collapse and one who sets low-substitutability work slows it. This is a design skill that can be taught at low cost. Comparison with edited, scripted online videos made for self-selected, motivated viewers is an unfair benchmark for a live classroom of mixed preparation and compulsory attendance. The part of the remedy within instructors' control is task design and the use of sampled verification.

## 4. Equity costs of verification

The second channel carries its own harms. An oral probe measures agency, and it also measures fluency, confidence and composure under questioning, which are unevenly distributed. A viva can disadvantage anxious and neurodivergent students, non-native speakers, and students whose competence is real but whose performance under a stranger's questioning is weaker, paralleling the detectors' false positives on non-native writers (Liang, Yuksekgonul, Mao, Wu and Zou, 2023). Process tracking through version histories and prompt logs can become surveillance, and a regime requiring students to document every keystroke to prove authorship places the heaviest burden on those least able to produce such records on demand. High-touch verification is also limited by staff time, and a large class without adequate staff cannot run it, which risks making well-funded courses assessable and mass courses not.

The model's design mitigates some of these costs without removing them. Sampled verification involves less surveillance than universal verification, and targeting concentrates probes on suspicious cases, so the typical honest student is rarely examined. Several probe formats, including written reflection, asynchronous code modification and a choice of defence mode, can widen the channel beyond live oral fluency. The move from artifact to agency buys validity at a cost that falls disproportionately on students who already bear the most.

## 5. Limitations

The model describes a measurement problem and a verification design and measures no real course, detector or cohort; the values 0.90, 0.58 and 6.5 percent are properties of a stipulated channel chosen for transparency. The substitution rule is a deterministic threshold, the probe is assumed to measure competence with little error, and deterrence depends on the stipulated probe penalty; a weaker penalty would move the sampling rate needed to reach a given validity. The model makes no claim that AI harms education. The tool that broke the authentication channel is also an instrument of learning, and the argument concerns only the weakness of an AI-assisted artifact as evidence of agency; disclosure frameworks that permit AI use and then require students to defend their work are consistent with the results. The model also leaves open whether the credential should be defended at all. If a degree functions mainly as a signal that sorts workers (Spence, 1973; Arrow, 1973; Caplan, 2018), the collapse of artifact validity is a crisis for the signal, and one response is to verify competence at the point of use, through work-sample trials and structured auditions. The model is neutral on that choice and implies only that, wherever competence is certified, the artifact alone no longer suffices.

## 6. Conclusion

For a long period the artifact stood in, cheaply and adequately, for the agency behind it, and institutions came to treat the proxy as the quantity measured. AI made substitution free and thereby raised the value of what the artifact had represented: a particular person's capacity to explain, reproduce, modify, transfer and defend the work. Assessment can now reach that capacity only by asking for it directly, through low-substitutability tasks and sampled, partly targeted verification probes.

## Reproducibility

The simulation is in `simulation/` (`analyses.py`, `figures.py`, `run_all.py`) and runs with `uv run python run_all.py`, seeded with 80240; it writes every modelled number to `simulation/output/results.json` and the figures to `simulation/output/figures/`. The run checks that the bisected half-validity substitutability lies inside the grid step where the sweep detects it, that the closed-form coin-flip evasion rate lies between the corresponding grid points, and that the finely resolved sampling knee reaches validity 0.80 within one grid step of the grid knee.

## References

Arrow, K. J. (1973). Higher education as a filter. *Journal of Public Economics*, 2(3), 193–216.

Boud, D., and Falchikov, N. (2006). Aligning assessment with long-term learning. *Assessment & Evaluation in Higher Education*, 31(4), 399–413.

Caplan, B. (2018). *The Case Against Education: Why the Education System Is a Waste of Time and Money*. Princeton University Press.

Cotton, D. R. E., Cotton, P. A., and Shipway, J. R. (2024). Chatting and cheating: ensuring academic integrity in the era of ChatGPT. *Innovations in Education and Teaching International*, 61(2), 228–239.

Dawson, P. (2021). *Defending Assessment Security in a Digital World: Preventing E-Cheating and Supporting Academic Integrity in Higher Education*. Routledge.

Gulikers, J. T. M., Bastiaens, T. J., and Kirschner, P. A. (2004). A five-dimensional framework for authentic assessment. *Educational Technology Research and Development*, 52(3), 67–86.

Liang, W., Yuksekgonul, M., Mao, Y., Wu, E., and Zou, J. (2023). GPT detectors are biased against non-native English writers. *Patterns*, 4(7), 100779.

McCabe, D. L., Treviño, L. K., and Butterfield, K. D. (2001). Cheating in academic institutions: a decade of research. *Ethics & Behavior*, 11(3), 219–232.

Messick, S. (1989). Validity. In R. L. Linn (Ed.), *Educational Measurement* (3rd ed., pp. 13–103). American Council on Education and Macmillan.

Perkins, D. N., and Salomon, G. (1992). Transfer of learning. In *International Encyclopedia of Education* (2nd ed.). Pergamon Press.

Sadasivan, V. S., Kumar, A., Balasubramanian, S., Wang, W., and Feizi, S. (2023). Can AI-generated text be reliably detected? *arXiv preprint* arXiv:2303.11156.

Sotiriadou, P., Logan, D., Daly, A., and Guest, R. (2020). The role of authentic assessment to preserve academic integrity and promote skill development and employability. *Studies in Higher Education*, 45(11), 2132–2148.

Spence, M. (1973). Job market signaling. *Quarterly Journal of Economics*, 87(3), 355–374.

Weber-Wulff, D., Anohina-Naumeca, A., Bjelobaba, S., Foltýnek, T., Guerrero-Dib, J., Popoola, O., Šigut, P., and Waddington, L. (2023). Testing of detection tools for AI-generated text. *International Journal for Educational Integrity*, 19, 26.
