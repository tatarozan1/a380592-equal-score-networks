"""Rational series enclosures for the s=2 limiting draw-network observables."""
from fractions import Fraction as F
from math import factorial

def series_bounds(r, z):
    assert 0 <= z <= 5 and r in (0, 1, 2)
    terms = list(range(r, 61, 3))
    lo = sum((z**h / factorial(h) for h in terms), F(0))
    h = terms[-1] + 3
    first = z**h / factorial(h)
    q = z**3 / ((h+1)*(h+2)*(h+3))
    assert q < 1
    return lo, lo + first/(1-q)

def mean_score_sign(x):
    a,b=series_bounds(0,x)
    c,d=series_bounds(1,x)
    return x*a-4*d,x*b-4*c

# Lambda fixed by the increasing mean x f'_1(x)/f_1(x)=4.
l,u=F("4.02166736175"),F("4.02166736177")
assert mean_score_sign(l)[1]<0<mean_score_sign(u)[0]
fl,fu=series_bounds(1,l)[0],series_bounds(1,u)[1]

def root_sign(x):
    # sign of λ*f_0(λ*x) − 4*x*f_1(λ), using monotonicity and enclosures
    flo=series_bounds(0,l*x)[0]
    fhi=series_bounds(0,u*x)[1]
    return l*flo-4*x*fu,u*fhi-4*x*fl

a,b=F("0.05410618449"),F("0.05410618452")
assert root_sign(a)[0]>0>root_sign(b)[1]
# Interior root unique by supercritical degree-law theorem. 0 < a < b < 1.
glo=series_bounds(1,l*a)[0]/fu
ghi=series_bounds(1,u*b)[1]/fl
eta_lo,eta_hi=1-ghi,1-glo
p1lo,p1hi=l/fu,u/fl

# Exact outward rounded intervals; asserts compare rational numbers.
claims = [
 ("lambda", l,u, "4.02166736175","4.02166736177"),
 ("xi", a,b, "0.05410618449","0.05410618452"),
 ("giant_fraction", eta_lo,eta_hi,"0.9883051395","0.9883051397"),
 ("same_component_probability",eta_lo**2,eta_hi**2,"0.9767470487","0.9767470491"),
 ("isolated_pair_count_divided_by_n",p1lo**2/8,p1hi**2/8,"0.0058349006","0.0058349008"),
]
for name,lo,hi,left,right in claims:
    assert F(left)<=lo<=hi<=F(right)
    print(f"{name}: [{left}, {right}]")
print("PASS: exact fractions, positive-series tails, bracketed unique interior solution.")
print("These enclose limiting constants, not finite-n probabilities.")
