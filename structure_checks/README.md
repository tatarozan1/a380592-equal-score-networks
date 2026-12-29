# Structural results: exact checks and mathematical scope
Run from the repository root with Python 3.9+ and assertions enabled:

    python3 -B structure_checks/run_checks.py
    python3 -B communication/network_data.py

The first command runs thirteen independent or complementary test scripts. Captured historical stdout is included next to the scripts. Numerical decimal approximations for Gaussian/theta/asymptotic quantities are labeled as such; rational brackets use exact integer arithmetic. This is not a full rerun of the original large Fourier computations. For those, see evidence/README.md. Neither the selected tests nor independent AI checks formalize the analytic proofs in Lean.

| Theorem / section of main note | Reproduction and scope |
|---|---|
| Weak connectivity | `discovery/A1_connectivity_check.py` verifies 100 capacity witnesses and literal three-club tally. `discovery/A3_assembly_check.py` validates the exact recurrence on all outcomes of small leagues and preserved score totals. |
| Rare islands | `final_extension/A1/check_fragmentation.py` checks 144 mixed factorial moments, partitions, and 280,000 exact three-island schedules at n=9; no asymptotic rate fitted. |
| Strong connectivity | `final_extension/A3/strong_regular_count.py` uses grouped residual-state DP and literal small fixtures; `regular_labelled_reference.py` enumerates indexed opponents independently, sharing state symmetry. Their n=12 total and connected counts agree. `check_directed_constants.py` certifies tilted record probabilities and odd-excess obstruction constants. |
| Upper boundary | `final_extension/A2/certify_upper_s2.py` and `final_extension/A6/check_upper_enclosures.py` use different rational series stops and positive tail estimates. These enclose limiting constants, not finite n error bars. |
| Scalar collisions and sign diagram | `discovery/A4_theta_check.py` checks 5,898 small parameter combinations and numeric theta moments. `final_extension/A4/phase_threshold.py` and `final_extension/A1/check_theta_round2.py` independently check rational inequalities and direct phase/Fourier sums. The proofs are in the paper. |
| Full joint outcome spectrum | `final_extension/A3/check_A5_spectrum.py` literally enumerates n=4 cases and checks the full covariance matrix using exact integer arithmetic; an additional invariant orbit has nonzero compensation. |
| 12-team three-view check | `final_extension/A6/check_n12.py` compares formal logarithm, direct partition sum and two covariance representations using exact historical selected count and moment CSVs. `communication/network_data.py` compares both types of connectedness, including fresh regular-profile DP. |

The `v5/A3` and `frozen/A1_Score_Histogram` subdirectories contain **only** preserved mathematical CSV inputs copied as read-only evidence. `discovery/A3_fixed_score_totals.csv` selects existing exact fixed-score totals. All are included for portable reproduction. The scripts were rerun on the selected package before release-candidate delivery. The main PDF contains the proofs. Its analytic dependencies, independent AI proof review, original arithmetic receipts and the absence of human peer review are clearly distinguished.
