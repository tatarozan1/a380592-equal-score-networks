#!/usr/bin/env python3
"""Independent small-budget transition replay for regular two-leg counts.
Enumerates each remaining labelled opponent in order; no grouped multinomial
transition from strong_regular_count.py is used. The state symmetry is shared.
"""
from itertools import product
from collections import Counter
from functools import cache
from math import comb
weights=Counter()
for choices in product((0,1,2),repeat=2):
    weights[sum(x==1 for x in choices),sum(x==2 for x in choices)]+=1
@cache
def total(s):
    if not s:return 1
    m=len(s)
    if sum(x-y for x,y in s)!=0 or any(x+y>2*(m-1) for x,y in s):return 0
    a,b=s[0];remaining=s[1:]
    buckets=Counter()
    def walk(i,w,l,st,multiplicity):
        if i==len(remaining):
            if w==l==0:buckets[tuple(sorted(st))]+=multiplicity
            return
        p,q=remaining[i]
        for (x,y),z in weights.items():
            if x<=w and y<=l and x<=q and y<=p:
                walk(i+1,w-x,l-y,st+[(p-y,q-x)],multiplicity*z)
    walk(0,a,b,[],1)
    return sum(z*total(x) for x,z in buckets.items())
a=[1];c=[0]
for n in range(1,13):
    a.append(total(((2,2),)*n))
    c.append(a[n]-sum(comb(n-1,j-1)*c[j]*a[n-j] for j in range(1,n)))
    print(n,a[-1],c[-1])
assert a[12]==20226547299125856521800 and c[12]==20225621007958407148800
print('PASS indexed-opponent regular recurrence; same integer and connectivity count, shared state symmetry.')
