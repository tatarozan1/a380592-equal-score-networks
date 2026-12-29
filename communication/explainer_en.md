# One point changes the network of an equal-score league

Condition a 12-team double round-robin 3–1–0 mathematical model on all teams having a specified common score. Ignore drawn fixtures and connect all decisive opponents.

- At 23 points, weak and strong directed connectivity both occur in about 29.0862% of schedules.
- At 24 points, weak connectivity rises to about 99.9992%, while mutual directed reachability falls to about 4.1704%.

![One point increases weak connectivity and decreases strong directed connectivity.](one_point_network.png)

These are exact counts. With fixed fixture count per pair as n grows, first-layer connectivity tends to zero, second-layer weak connectivity tends to one, and second-layer strong connectivity is exponentially rare. The probabilities concern different uniformly weighted score-conditioned ensembles, not actual football predictions.

## Can one point change the link between two unrelated football matches?

**Yes, in this mathematical league model.** Imagine A–B and C–D, with four different clubs. A win earns 3 points, a draw earns 1 for each side, and a loss earns 0. Seven teams each play the others twice. All possible sequences of match outcomes count equally. We look only at the seasons in which all seven teams end on the same specified score.

If each team has **13 points**, learning that A–B drew raises the probability of a C–D draw from 83.33% to 84.07%. If each team has **14 points**, learning the same fact lowers it from 66.67% to 66.35%. These are exact counts, not a simulation; the effect sizes are small but their signs differ.

![Before and after observing a draw in a disjoint match: 13 points gives +0.737 percentage points, 14 points gives −0.314 percentage points. Uniform seven-team double league, 3–1–0 scoring.](one_point_reversal.png)

### Why should the matches be related?

All the match results contribute to the final points table. If we know the table is tied at a particular score, the available possibilities for one match are constrained by the possibilities for others, even with no shared club. When each club has one point more than the all-draw total, its record is forced: exactly one win and one loss. With two extra points, the records are no longer rigid. The proof compares possible schedules by changing a few fixture outcomes while leaving the required points unchanged. This makes the sign comparison quantitative.

This is **not** a theory that one goal affects another stadium. It is the dependence produced by conditioning on a global mathematical constraint. Changing from 13 to 14 means choosing a different collection of seasons, not changing the final score of one season.

### Beyond seven teams

For n teams and k fixtures per pair, use the common scores k(n−1)+1 and k(n−1)+2.

Our finite sign theorem shows that the first has positive draw covariance for n≥4. The second has negative covariance for n≥2048k², with stronger sufficient bounds n≥72 when k=1 and n≥500 when k=2. Once the relevant bound is met, moving the common score up by one point reverses the sign for two specified matches between four distinct teams. We do not claim the bounds are optimal or that all n≥7 have this property.

### A second surprise: two different cycle laws

In the double league, consider scores just inside the lowest and highest possible shared points. At the lower score 2n−1, every club has two decisive fixtures (one win, one loss). At the upper score 3n−4, every club has two drawn fixtures. Connecting teams only by those rare-result fixtures therefore produces degree-two networks in both cases. The lower cycles are directed; the upper cycles are undirected.

The chance that two specified clubs share a connected component tends to 1/2 at the lower edge and 2/3 at the upper edge as n grows. These are two distinct limiting laws, not percentages measured by simulation, nor the 13/14 pair above.

![Two rare-result networks of degree two; shared component limits 1/2 for decisive cycles and 2/3 for draw cycles.](two_endpoint_cycles.png)

A further exact result is the fourteen-team count: 22252127440922723671484140835914794066918317347642809342617636913730129 equal-score sequences across all common scores. This 71-digit integer independently agrees with Eray Zeki Sah's published computation. The emphasis is not priority for the number; it is the additional mathematical structure.

## How to know what is being claimed

Read the [research note](../paper/one-point-changes-the-network.pdf), its [technical companion](../paper/equal-score-league-enumeration.pdf), and the [evidence guide](../evidence/README.md). The seven-team figure has exact data and a short arithmetic check. This is AI-assisted mathematical research, independently examined in AI technical reviews, not human peer review. It makes no claim about historical priority or predictions for actual leagues.
