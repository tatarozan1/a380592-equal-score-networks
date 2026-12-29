# Uniform multiple-round negative dependence: finite switching supplement

**Statement.** There are n labelled teams, k≥1 distinguishable fixtures for each unordered pair, and uniform results conditional on all teams having the same **fixed** final score P=k(n−1)+2 in the 3–1–0 scoring system. Let c be the covariance between the draw indicators of two specified fixtures whose four teams are distinct. Then c<0 for n≥2048k². For k=1, n≥72 already suffices. For k=2, the stronger n≥500 threshold of the double-round theorem remains. None of these sufficient thresholds is asserted to be least. Together with the earlier positive-dependence theorem one point above the all-draw score, the result gives a one-point reversal for these ranges, including some k growing with n. Conditioning on equality without fixing P is a different model.

For feasibility n≥5, give each team wins over its next two cyclic successors in a common fixed slot and draw all other matches. All used opponent pairs are distinct, and each team has two wins and two losses.

## 1. Geometry of decisive fixtures

Draw and decisive indicators are complements so their covariances agree. For each count of wins W_i and losses L_i, the score equation gives L_i=2W_i−2. There are 2n decisive fixtures. Direct each from winner to loser. Define h_i=3W_i−2 (decisive degree), V=Σ_i(W_i−2)², s=E[V]/n, T=Σ_i h_i²=16n+9V, and m_ij as the number of decisive fixtures of pair {i,j}. Write Z=Σ_{i<j} binom(m_ij,2), including pairs of distinct slots regardless of orientation. At multiplicity at least three, Z is not the number of multiply occupied pairs.

The number of ordered pairs of decisive fixtures whose four teams are distinct is

    (2n)(2n−1) − Σ_i h_i(h_i−1) + 2Z.

The last term corrects subtracting a pair sharing both endpoints twice. The number of ordered disjoint fixtures in the full schedule is k² n(n−1)(n−2)(n−3)/4, and each fixture is decisive with probability 4/[k(n−1)] by symmetry. Taking expectations, then subtracting the squared marginal, gives the exact identity

    Q := k²(n−1)(n−2)(n−3)c/4
       = 2 − 8/(n−1) + 2E[Z]/n − 9s.                    (1)

This direct counting includes k=1.

## 2. Win dispersion bound (first switch)

Let A count teams winning two games. Write N_j for the number of teams that win j games; Γ(i) denotes the set of distinct decisive neighbors of i. Choose an ordered pair a,b among these A teams, with no adjacency and no common neighbor in the decisive graph. Move either of a's two winning arcs and both of a's losing arcs from a to b, preserving their original distinct slot labels at each opponent pair. Every destination pair was wholly drawn. The records change from (2,2),(2,2) to (1,0),(3,4), preserving all scores. This operation is valid even if two moved arcs share an opponent, since their labels remain distinct.

For fixed a there are at least A−1−h_a−Σ_{j∈Γ(a)} h_j possible b. Each regular a has h_a=4, and a vertex j has at most h_j neighbors. The total forward witness count is thus at least 2(A²−5A−T). For the inverse, choose the ordered teams with records (1,0),(3,4), one of the latter's three wins, and two of its four losses. This reconstructs the predecessor uniquely if valid, giving at most 18N_1N_3 inverse witnesses. The uniform counting measure yields

    E[A²−5A−T] ≤ 9E[N_1 N_3] ≤ (9/4)E[(n−A)²].

For x∈[0,1], x²−9(1−x)²/4 ≥ (13x−9)/4 because their difference is 5x(1−x)/4. Also n−A≤V, A≤n and T=16n+9V. Substituting gives n(4−13s)/4≤21+9s. Hence

    s ≥ (4n−84)/(13n+36).                                (2)

Neither the inverse witness count nor the degree argument depends on k. In particular the bound is ≥3/10 for n≥948, since it is increasing.

## 3. Multiple-occupancy bound (second switch)

Use H=64k, calling a team low if h_i≤H. Split Z=Z_lo+Z_hi depending on whether both endpoints are low. On each pair, binom(m,2)≤(k−1)m/2. Every high pair contributes at least one copy of each incidence to the high-vertex degree sum, so pointwise

    Z_hi ≤ (k−1)Σ_{i: h_i>H} h_i/2 ≤ (k−1)T/(2H).

On a low pair mark an ordered pair (e,u) of distinct decisive fixtures, letting e=a→b move and keeping the specific fixture u unchanged. There are 2Z_lo choices. Select f=x→y with both its endpoints outside Γ(a)∪Γ(b). This union contains a and b. Replace e,f with a→y and x→b, carrying the original two slot indices to the new pairs. All four endpoints are distinct; both new pairs were wholly drawn. The operation preserves each team's records.

For each (e,u) there were 2n candidate partner fixtures. The number excluded is at most Σ_{j∈Γ(a)∪Γ(b)} h_j. Summing the failures over all (e,u), the count incident to a fixed low vertex i is at most Σ_j m_ij(m_ij−1)≤(k−1)h_i≤(k−1)H; and Σ_iΣ_{j∈Γ(i)}h_j≤Σ_j h_j²=T. Thus the total forward witness count is at least 4n Z_lo−(k−1)HT.

In the output, specify the original unchanged marked slot u, the orientation of removed e on its pair (two possibilities), and the outgoing replacement arc from a and incoming replacement arc to b. Their identities include their slot labels. This descriptor recovers e and f uniquely (including slot indices), even when several other parallel games have survived. Some possible descriptors may be invalid and overcounting them is harmless. Per marked low–low surviving slot on {i,j} there are at most 2h_i h_j≤H(h_i+h_j) inverse choices. Summing over actual surviving low–low slots gives at most HT. Therefore double counting over accepted schedules gives

    4n E[Z_lo] ≤ k H E[T],
    E[Z]/n ≤ (16+9s) [ kH/(4n) + (k−1)/(2H) ].             (3)

For n≥2048k², the two terms in brackets are each ≤1/128. Combining (1)–(3),

    Q ≤ 2 − 9s + (16+9s)/32 = 5/2 − 279s/32 ≤ −37/320 < 0.

For the single-round case, Z=0 identically. Equation (2) alone gives

    Q ≤ −(10n²−734n+1116)/[(n−1)(13n+36)].

The numerator inside parentheses equals 108 at n=72 and its forward difference is 20n−724>0 thereafter. This proves the stronger single-round sufficient bound. The separate double-round n≥500 proof remains in the paper.

## Evidence scope

The proof is a finite labelled-witness argument, not an extrapolation from simulation. The two regression programs in this directory check exact normalization and invertible switches on deterministic constructed schedules at n=16 for k=1,2,3,4,5,8. Neither program exhaustively counts these populations or proves the sign for every n,k. The sharper neighbor-union variant checks 664 inverse replays, 366 with three or more marked slots on the original pair. The earlier profile-conditional regression includes the separate weaker 10000k² and n≥83 estimates; these are not the final thresholds. The proof and arithmetic were separately reviewed in an AI-assisted limited internal check, not human peer review or Lean formalization.
