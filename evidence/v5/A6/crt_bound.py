#!/usr/bin/env python3
"""Rigorous exact integer upper bounds for the 3/1/0 labelled two-leg league.
No production transforms, OEIS terms, or empirical probabilities are used."""
from math import comb,gcd,log2,isqrt,prod
from functools import lru_cache
import sys, csv
from pathlib import Path

def terminal_table():
    z={}
    for row in csv.DictReader((Path(__file__).with_name("tail_max.csv")).open()):
        m,d,v=(int(row[k]) for k in ("n","d","max_profile_count")); z.setdefault(m,[]).append((d,v))
    return z

def power(n,a,b):
    v=[1]
    for _ in range(n):
        w=[0]*(len(v)+3)
        for j,z in enumerate(v):
            w[j]+=b*z;w[j+1]+=a*z;w[j+3]+=b*z
        v=w
    return v

def duo(u,a,b):
    out=[[0]*(len(u)+6) for _ in range(len(u)+6)]
    steps=((6,0,b*b),(0,6,b*b),(3,3,2*b*b),(2,2,a*a),(4,1,2*a*b),(1,4,2*a*b))
    # only the symmetric upper triangle is queried
    for i in range(len(out)):
        for j in range(i,len(out)):
            out[i][j]=sum(z*u[i-x]*u[j-y] for x,y,z in steps if 0<=i-x<len(u) and 0<=j-y<len(u))
    return out

def bounds(n,a,b,group2=True,terminal=False):
    T=terminal_table() if terminal else {}
    F=[power(2*r,a,b) for r in range(n)]; tail=[1,1]
    for m in range(2,n):
        best=max(F[m-1])*tail[-1]
        if group2:
            V=duo(F[m-2],a,b)
            best=min(best,max(max(w) for w in V)*tail[-2])
        if m in T: best=min(best,max(v*a**d*b**(m*(m-1)-d) for d,v in T[m]))
        tail.append(best)
    V=duo(F[n-2],a,b) if group2 else []
    M=n*(n-1); result=[]
    for p in range(2*(n-1),3*(n-1)+1):
        d=3*M-n*p
        U=F[n-1][p]*tail[n-1]
        if group2: U=min(U,V[p][p]*tail[n-2])
        # weighted all leagues with D=d and distinguished slots; exact integer floor
        result.append(min(U//(a**d*b**(M-d)),comb(M,d)*(1<<(M-d))))
    return result

def prime(x): return x>1 and all(x%i for i in range(2,isqrt(x)+1))
def primes_for(n,L,bits): return [p for p in range(1+n*L,1<<bits,n*L) if prime(p)][::-1]
def run(n=14):
    BASE=n*prod(max(power(2*r,1,1)) for r in range(1,n))
    one=sum(bounds(n,1,1,False)); two=sum(bounds(n,1,1,True))
    # This particular short rational set is not claimed optimal.
    qs=[(a,b) for b in range(1,6) for a in range(1,11) if gcd(a,b)==1]+[(1,8),(1,16),(1,32),(16,1),(32,1)]
    best=[None]*n; qstar=[None]*n
    for a,b in qs:
        for i,v in enumerate(bounds(n,a,b,terminal=True)):
            if best[i] is None or v<best[i]: best[i]=v;qstar[i]=(a,b)
    B=sum(best)
    print("n =",n)
    for i,z in enumerate(best): print(f"P={2*(n-1)+i} best weighted bound={z} tilt={qstar[i][0]}/{qstar[i][1]}")
    for name,z in [('triangular',BASE),('fixed first team',one),('fixed first pair',two),('best weighted block',B)]:
        print(f"{name}: {z} bits={log2(z):.6f}")
    for L in [3*(n-1)-2,3*(n-1),3*(n-1)+1]:
        for bits in [15,16]:
            P=primes_for(n,L,bits); sizes=[next((m for m in range(1,len(P)+1) if prod(P[:m])>z),None) for z in [BASE,B]]
            print(f"L={L} p<2^{bits} primes={len(P)} counts={sizes}")
    return B
if __name__=='__main__': run(int(sys.argv[1]) if len(sys.argv)>1 else 14)
