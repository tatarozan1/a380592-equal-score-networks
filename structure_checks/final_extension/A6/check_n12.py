#!/usr/bin/env python3
"""Hostile check of exact n=12 linkage using the coefficient of formal log A.
Reuses historical integer counts; not a new league or moment enumeration.
"""
from fractions import Fraction as F
from collections import Counter
from math import comb, factorial
from pathlib import Path
import csv
ROOT=Path(__file__).resolve().parents[2]
def rows(p):return list(csv.DictReader((ROOT/p).open(newline="")))
def partitions(n,m):
    if n==0:yield ()
    for i in range(m,n+1):
        for t in partitions(n-i,i):yield (i,)+t
def formal_log_count(A,n,m):
    result=F(0)
    for p in partitions(n,m):
        l=len(p)
        term=F((-1)**(l+1)*factorial(l-1)*factorial(n))
        for j,t in Counter(p).items():
            term*=F(A[j],factorial(j))**t/factorial(t)
        result+=term
    assert result.denominator==1
    return int(result)
def coefficient_check(R,expected_count,expected_dis,cov_expected,energy_expected):
    m=R+1
    A={0:1,1:0,2:2 if R==1 else 0,3:16 if R==1 else 10}
    for n in range(4,12):
        row=next(x for x in rows(f'v5/A3/n{n}.csv') if int(x['P'])==2*(n-1)+R)
        A[n]=int(row['A'])
    row=next(x for x in rows('frozen/A1_Score_Histogram/score_distribution.csv') if int(x['common_score'])==22+R)
    A[12]=int(row['exact_count'])
    C=formal_log_count(A,12,m)
    assert A[12]==expected_count and A[12]-C==expected_dis
    # Compare against direct decomposition of disconnected graphs, all possible partitions.
    cnt=0
    for p in partitions(12,m):
        if len(p)<2:continue
        term=F(factorial(12))
        for j,t in Counter(p).items():
            term*=F(formal_log_count(A,j,m),factorial(j))**t/factorial(t)
        assert term.denominator==1 and term>=0
        cnt+=term
    assert cnt==expected_dis
    n=12; P=22+R
    r=rows(f'v5/A3/n12_pilot/P{P}_moments.csv')[0]
    a=int(r['A']); S=int(r['ordered_disjoint_decisive_incidence'])
    q=3-F(P,11); decisive=1-q
    cov=F(S,a*n*(n-1)*(n-2)*(n-3))-decisive**2
    assert a==A[12] and cov==cov_expected
    # Same marked-record covariance via row/interaction pair energy.
    wv=F(int(r['weighted_pivot_win_dispersion_squared']),a)
    parallel=F(int(r['weighted_pivot_double_decided_pairs']),a)/(n-1)
    mu=2*decisive
    v=mu+2*parallel-mu**2
    u=9*wv
    e1=n*u/(n-2)
    energy=comb(n,2)*v
    covariance=F(4*(energy-(n-2)*e1),4*n*(n-1)*(n-2)*(n-3))
    assert covariance==cov and e1/energy==energy_expected
    print(f'P={P} A={a} C={C} disconnected={expected_dis}')
    print(f'  Pr connected={F(C,a)} ({100*float(F(C,a)):.10f}%)')
    print(f'  draw covariance={cov}; before={q}; after={q+cov/q}; change={100*float(cov/q):+.10f} pp')
    print(f'  spectral team-mode fraction={e1/energy} ({100*float(e1/energy):.10f}%, threshold 10%)')
if __name__=='__main__':
    coefficient_check(1,562119540928,398620328128,F(83912822,96614296097),F(0))
    coefficient_check(2,484975117503418379523400,3878549019094210120,
                      F(-721902310582639393186,666840786567200271844675),
                      F(455185301443136727738,2747097237974768794415))
    print('PASS formal logarithm / direct partitions / two covariance representations; stored counts not recomputed.')
