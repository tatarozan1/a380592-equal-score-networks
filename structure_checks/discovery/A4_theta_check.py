#!/usr/bin/env python3
"""Small exact arithmetic and numerical sanity checks for A4 theta consequences.
Not a counting engine and not a proof or finite-n league simulation."""
from fractions import Fraction as F
from math import gcd, lcm, pi, exp

count=0
for w in range(1,81):
    for d in range((w+1)//2):
        if gcd(w,d)!=1: continue
        b=w-2*d
        assert b>0
        gamma=F(3*w*w-b*b,6*(3*w*w+b*b))
        divs=[j for j in range(1,b+1) if b%j==0]
        t=b
        while t%3==0: t//=3
        ta=sum(t%j==0 for j in range(1,t+1))
        for g in divs:
            assert (6*g*gamma).denominator>1
        for k in range(1,7):
            T=lcm(3,b)
            phases=[(gcd(n,b),F(gcd(n,b))*(gamma-F(k*(n-1),3))%1) for n in range(T)]
            circ={(g,min(x,1-x)) for g,x in phases}
            expected=(len(divs) if k%3==0 else (3*len(divs) if b%3 else len(divs)+ta))
            assert len(circ)==expected,(w,d,k,len(circ),expected)
            assert all(x not in (0,F(1,2)) for g,x in phases)
            count+=1
print(f'Exact rational phase sanity: {count} primitive scoring/leg parameter triples checked; all pass.')
assert F(8,9)**3>F(9,14)
assert (1+F(1,512))/(1-F(1,512))**5<F(21,20)
assert F(84*3,8**3)<F(9,14)
print('Rational inequalities for k=1 and k>=3: PASS.')
# Independent direct discrete-normal moments (real-space), not product derivatives.
b=1; gamma=F(13,84); V=F(14,9)
for k in range(1,9):
    s=F(k,9); arr=[]
    for r in range(3):
        c=float(F(k*(r-1),3)-gamma)
        c-=round(c)
        ws=[(m,exp(-((m-c)**2)/(2*float(s)))) for m in range(-20,21)]
        z=sum(p for _,p in ws); mean=sum(m*p for m,p in ws)/z
        var=sum((m-mean)**2*p for m,p in ws)/z
        coeff=4*var/k**2-4/(9*k)+4/(81*k*float(V))
        arr.append(coeff)
    want=('+- -'.replace(' ','') if k==1 else '--+' if k==2 else '+++')
    assert ''.join('+' if x>0 else '-' if x<0 else '0' for x in arr)==want
    print('k=%d '%k+'  '.join(f'{v:+.9f}' for v in arr))
