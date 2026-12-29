#!/usr/bin/env python3
"""Exact rational proof-side bounds, then small floating sanity computations.
Ordinary stdlib; no full league simulation, no fitting of proof constants."""
from fractions import Fraction as F
from math import gcd, pi, exp, cos, log, floor
assert (1+F(1,64)**2)*(1+F(1,64))/(1-F(1,64))**7<F(5,4)
assert 640*F(2**2,8**2)==40<54
assert (1+F(1,64))/(1-F(1,64))**5<F(5,4)
assert 100*F(2,64)<F(9,2)
assert 512*(F(64,729)+F(1,504))<54
assert sum(2*F(9,11)**(2*j+1)/F(2*j+1) for j in range(5))>F(20,9)
assert 72*F(1,10)*(F(6,7)+F(1,5))/F(9,8)**4>F(9,2)
assert F(160,64)/(1-F(1,8**4))<F(9,2)
assert 100*F(1,128)<72*F(1,2)/(F(9,8)**4)
print('9 exact rational proof-side inequalities: PASS')
alpha=2*pi*pi/9

def neglogdd(h,x):
    q=exp(-alpha*h); C=cos(2*pi*x)
    out=0.0;a=q
    for _ in range(40):
        out+=a*((1+a*a)*C+2*a)/(1+2*a*C+a*a)**2
        a*=q*q
    return 8*pi*pi*out

def Q(g,k,j,gamma):
    h=k*g*g
    return h*neglogdd(h,g*gamma-j/3)-9*(1-6*gamma)

def critical(g,k,j):
    low,high=1/12,1/6
    if Q(g,k,j,low)>=0:return 'all negative'
    if Q(g,k,j,high)<=0:return 'all positive'
    for _ in range(65):
        mid=(low+high)/2
        if Q(g,k,j,mid)<0:low=mid
        else:high=mid
    return (low+high)/2

print('Illustrative phase thresholds (unvalidated float, not proof values):')
for g,k in [(1,1),(1,2),(1,3),(1,4),(2,1),(3,1)]:
    print(g,k,[critical(g,k,j) for j in range(3)])
print('g=1 worst phase, critical score ratio R=w/b for selected k:')
for k in range(2,7):
    z=critical(1,k,0)
    R=((1+6*z)/(3*(1-6*z)))**0.5
    print(k,round(R,8))

def worst_threshold(R):
    # Compare actual positive baseline in a cancellation-safe expression.
    baseline=18/(3*R*R+1); gamma=(1-2/(3*R*R+1))/6
    lo,hi=1.0,2.0
    while hi*neglogdd(hi,gamma)>baseline:hi*=2
    for _ in range(65):
        mid=(lo+hi)/2
        if mid*neglogdd(mid,gamma)>baseline:lo=mid
        else:hi=mid
    return (lo+hi)/2

print('Near-balance examples R, continuous critical t, integer K, asymptotic t approximation:')
for R in [1,2,3,5,10,100,10_000,1_000_000]:
    t=worst_threshold(R)
    approx=(2*log(R)+log(log(R))+log(6))/alpha if R>1 else None
    print(R,f'{t:.9f}',floor(t)+1, f'{approx:.9f}' if approx is not None else '-')
# Cross-check minimum of coefficients over actual residue classes in a modest grid.
N=0
for w in range(1,41):
  for d in range((w+1)//2):
    if gcd(w,d)!=1:continue
    b=w-2*d; gamma=(3*w*w-b*b)/(6*(3*w*w+b*b)); period=3*b
    for k in range(1,9):
      vals=[]
      for n in range(period):
        g=gcd(n,b); j=(g*k*(n-1))%3
        vals.append(Q(g,k,j,gamma))
      assert abs(max(vals)-Q(1,k,0,gamma))<=1e-10
      N+=1
print('Worst phase floating sanity',N,'primitive scoring/leg triples: PASS')
