# One point changes the network of an equal-score league

**Ozan TATAR — research project lead | Human-directed, AI-assisted mathematical research | OEIS A380592.** Open research note and companion for examination, not a human-peer-reviewed publication. The results concern a uniform counting model, not real football forecasts.

## One point, two opposite connectivity effects

Delete drawn matches and connect the two teams of every decisive fixture. In the 12-team double round robin, all labeled schedules are uniformly counted conditional on the same specified common score. When that score goes from 23 to 24:

| Common score | Weak connectivity | Strong directed connectivity |
|---:|---:|---:|
| 23 | 29.0861998% | 29.0861998% |
| 24 | 99.9992003% | 4.1704451% |

![Two bars per score show weak and strong connectivity both 29.09% at 23 points; at 24 points weak connectivity is 99.9992% and strong connectivity 4.17%.](communication/one_point_network.png)

Weak connectivity forgets directions. Strong connectivity keeps a winner-to-loser direction on each decisive match and requires mutual directed reachability between all clubs. These are exact fractions from fixed-score counts and a separately checked regular-record recurrence. Not simulations or real football forecasts.

**General results.** At the first excess R=1 above the all-draw score, connectivity has probability asymptotic to exp(1+1/(2k))/n. For any fixed R≥2 and fixed k, weak connectivity tends to one; the complementary probability has an explicit leading constant and exponent (R−1)(ceil(2R/k)+1). Multiple minimal islands obey an exact factorial hierarchy. At R=2, strong connectivity in contrast is asymptotically a positive constant times sqrt(n) × π(2)^n, where π(2)≈0.5888161 is independent of k. The finite example illustrates these opposite limits, but asymptotic errors are not effective finite-n bounds.

**Other structural theorems in the final note:** heterogeneous draw degrees near the upper score boundary and a giant component law (at two points below the maximum its limiting size is about 98.8305%); equality-only theta-curvature coefficients and their complete leading sign classification for primitive nonbalanced scoring, including the near-balanced leg-count scale; and an exact covariance spectrum for three-outcome fixture indicators with a signed score compensation identity.

The classical assembly, configuration, spectral and theta techniques are identified with their prior literature. The new results are model-specific mathematical consequences and extensions, not claims of global priority.

## The question

Suppose A–B and C–D are matches involving four different teams. Every pair of teams plays twice, with three possible match outcomes (win: 3 points, draw: 1 each, loss: 0). Consider all possible labeled sequences of match outcomes equally likely.

What happens if we only look at seasons in which every team finishes on the same specified score? Does learning that A–B drew change the probability that C–D drew?

![Exact seven-team example: when every team finishes on 13 points, learning A–B drew raises C–D's draw probability from 83.33% to 84.07%; at 14 points, the probability falls from 66.67% to 66.35%. Four distinct teams, uniform model.](communication/one_point_reversal.png)

In this example the changes are small yet have opposite signs. They come from the global score constraint, not from real teams or causal effects.

## The mathematics

Let there be **n** labeled teams and **k** distinguished fixture slots per team pair, scored 3–1–0. Let **P** denote the common points on which every team's final score is conditioned. The all-draw score is k(n−1).

- At P = k(n−1)+1, two disjoint fixtures' draw indicators have strictly positive covariance for n ≥ 4.
- At P = k(n−1)+2, their covariance is strictly negative whenever n ≥ 2048 k². Stronger sufficient bounds for k=1 and k=2 are n ≥ 72 and n ≥ 500, respectively. These are not claimed to be the least thresholds. The seven-team exact example is not a theorem about all seven-or-more-team leagues.
- This finite switching proof is distinct from the eventual-in-n negative sign theorem for fixed positive excess R ≥ 2; neither justifies extrapolation to arbitrary scores or all scoring systems.
- In the double league, the rare-result networks at the first lower score and the first upper score have degree two but different limiting component laws: two specified teams are in the same component with probabilities tending respectively to 1/2 (decisive games) and 2/3 (drawn games).

![At opposite score endpoints in the double league, the probability that two given clubs share a rare-result component tends to 1/2 for lower-end decisive cycles and 2/3 for upper-end draw cycles. Schematic cycles, not samples.](communication/two_endpoint_cycles.png)

The companion also treats exact counts, arithmetic support, general scoring, conditional laws and periodic scalar asymptotics. Its normalized corrections go through order n⁻³ with an O(n⁻⁴) remainder in the original scoring model. Asymptotic errors are not finite numerical confidence intervals. Fixing the common score is not the same as conditioning only on equality of all scores.

## Read, question, reproduce

| Resource | What it contains |
|---|---|
| [Research note (PDF)](paper/one-point-changes-the-network.pdf) | Full integrated proof: weak/strong connectivity, fragmentation, draw covariance, theta and upper network law |
| [Technical companion (PDF)](paper/equal-score-league-enumeration.pdf) | Extended proofs and supporting theoretical/computational results |
| [Plain-language explanation in English](communication/explainer_en.md) · [Türkçe anlatım](communication/explainer_tr.md) | The conditional model, figures, and what the results do and do not mean |
| [Structural verification](structure_checks/README.md) | 13 small/reused-count and rational certificate scripts, including independently checked exact topology |
| [Evidence entry point](evidence/README.md) | Actual computation files, commands, receipts, limitations and replay instructions |
| [Figure data and calculation](communication/seven_team_counts.csv) · [script](communication/figure_data.py) · [alt text](communication/figure_alt_text.md) | Exact input integers, before/after probability calculations, reproducible rendering |

Start at the repository root, with Python 3 and its standard library:

```sh
python3 -B communication/figure_data.py
```

Expected exact output (reformatted for clarity):

```
P=13: 5/6 -> 4048/4815; covariance 71/11556
P=14: 2/3 -> 121408885/182975158; covariance -1723661/823388211
PASS exact cross-table arithmetic; no enumeration or new proof
```

This check transforms two records of exact counts, from marked-decisive outcomes and fixed-fixture enumeration. To reproduce both figure files, add `--figures` (Matplotlib required, tested with 3.10.8).

For the deeper checks, use the evidence entry point. It describes how to verify the packaged records and which checks are fresh, historical, or optional. The main verification routes are not a Lean proof of the asymptotic analysis, not a rerun of all large computations, and not a human mathematical review.

## Exact counts and prior work

For fourteen teams in a double 3–1–0 round robin, the number of equal-points schedules, summed over every possible common score, is

```text
22252127440922723671484140835914794066918317347642809342617636913730129
```

There is no priority claim for this value. It matches the independently published team-elimination computation by Eray Zeki Sah ([pinned source, 28 December 2026](https://github.com/erayzeki/a380592/commit/a2f2e9597f3bd84de108fe995fabe1e5bada4775)). This project's count comes from one complete Fourier–CRT reconstruction, with four additional residues from a different grid and independent team-action congruences. The grids share traversal/weighting ideas: the four residues do not form a second complete reconstruction. Comparing the deposited integer with Sah's does not constitute a replay of his computation or endorsement of the other theorems.

The problem and early computations come from [Jehn, Habermann and Lavrov](https://arxiv.org/abs/2503.14509) and are tracked at [OEIS A380592](https://oeis.org/A380592). Mete Özgür Polat reported the nine- and ten-team values; [Yusuf Ersoy](https://github.com/yusufersoy06/a380592-lean) documents matching eleven- and twelve-team values. Full contextual references, including classical switching and enumeration techniques, are in the PDFs. This project is a study of mathematical structure, not a chronological claim about who reached a number first.

## AI disclosure and status

Ozan TATAR initiated and led the project, selected the problem, directed the research priorities, coordinated multiple AI work streams, requested independent cross-checks, and set acceptance and publication decisions. AI agents provided substantial mathematical derivation, coding, computations, manuscript drafting and technical reviews under that direction. This is human-directed, AI-assisted research, not an autonomous AI publication or a claim of human peer review. Only the expressly identified finite model/filter/CRT statements were formalized; analytic proofs and full large-residue computations were not verified in Lean. No institutional affiliation, historical-priority claim or external endorsement is asserted. The project is open to mathematical scrutiny; rights and attribution are described in RIGHTS_STATUS.md.


## Release integrity and paper sources

Run from this directory: python3 -B verify_release.py

See [PDF build notes](paper/BUILD.md), [verification scope](evidence/README.md), and [rights status](RIGHTS_STATUS.md). The archival PDF files are authoritative; fresh TeX builds may differ in metadata. The full paper includes the uniform finite theorem and the new structural theorems. See the section titles and PDF bookmarks. The 13 structural checks can be rerun with python3 -B structure_checks/run_checks.py. The finite arithmetic checker is not a machine-checked proof of the whole theorem.

## License and citation

[MIT code](LICENSE-CODE) and [CC BY 4.0 text/visual materials](LICENSE-CONTENT.md), only insofar as rights exist and are held by the project organizer. See [scope and attribution](RIGHTS_STATUS.md), [AI disclosure](AI_USE.md), and [citation metadata](CITATION.cff).
