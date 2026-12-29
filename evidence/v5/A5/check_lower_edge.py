#!/usr/bin/env python3
"""Football fixed-excess boundary: independent finite checks. Python stdlib only.
Usage: python3 check_lower_edge.py [--baseline /path/to/extracted/V4]
"""
import argparse, csv, itertools, json, math, platform
from collections import Counter
from decimal import Decimal, getcontext
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path
from math import factorial as fac

def cycles(n,k):
    # z^j coefficients of H=exp(-z-z^2/2k): H'=(-1-z/k)H.
    c=[Q(1)]
    for j in range(1,n+1):
        c.append((-c[-1]-(c[-2]/k if j>=2 else 0))/j)
    z=fac(n)*k**n*sum(c)
    assert z.denominator==1
    return z.numerator

def direct(n,k,w,d, with_degrees=False):
    pairs=list(itertools.combinations(range(n),2))*k
    scores=[0]*n; wins=[0]*n; hist=Counter()
    def recurse(a):
        if a==len(pairs):
            if min(scores)==max(scores):
                hist[(scores[0],tuple(wins)) if with_degrees else scores[0]]+=1
            return
        i,j=pairs[a]
        for ds,dt,a1,b1 in ((w,0,1,0),(0,w,0,1),(d,d,0,0)):
            scores[i]+=ds; scores[j]+=dt; wins[i]+=a1; wins[j]+=b1
            recurse(a+1)
            scores[i]-=ds; scores[j]-=dt; wins[i]-=a1; wins[j]-=b1
    recurse(0)
    return hist

def count_orientation_table(W,L,k):
    # For a fixed profile, extract coefficient of directed multiplicities.
    n=len(W); pairs=list(itertools.combinations(range(n),2))
    @lru_cache(None)
    def f(a,win,loss):
        if a==len(pairs):
            return int(not any(win) and not any(loss))
        i,j=pairs[a]; z=0
        for ij in range(min(k,win[i],loss[j])+1):
            for ji in range(min(k-ij,win[j],loss[i])+1):
                x=list(win); y=list(loss)
                x[i]-=ij; y[j]-=ij; x[j]-=ji; y[i]-=ji
                z+=math.comb(k,ij)*math.comb(k-ij,ji)*f(a+1,tuple(x),tuple(y))
        return z
    return f(0,tuple(W),tuple(L))

def finite_profile_count(n,k,w,d,R):
    b=w-2*d
    if n*R % b: return 0
    N=n*R//b
    # Independently aggregate degree classes with their label multiplicities.
    ans=0
    max_degree=(n-1)*k
    supp=[(x,((w-d)*x-R)//d) for x in range(max_degree+1)
          if ((w-d)*x-R)%d==0 and 0<=((w-d)*x-R)//d<=max_degree-x]
    for profile in itertools.combinations_with_replacement(supp,n):
        W=tuple(x for x,_ in profile); L=tuple(y for _,y in profile)
        if sum(W)!=N or sum(L)!=N: continue
        mul=fac(n)//math.prod(fac(c) for c in Counter(profile).values())
        ans+=mul*count_orientation_table(W,L,k)
    return ans

def stub_test(W,L,k):
    # Exhaust all distinguishable stub bijections, then integrate the slot marks exactly.
    s=tuple(i for i,x in enumerate(L) for _ in range(x))
    t=tuple(i for i,x in enumerate(W) for _ in range(x))
    N=len(s); n=len(W)
    g=Q(0); totals=[Q(0),Q(0),Q(0)]
    for perm in itertools.permutations(range(N)):
        c=Counter((i,t[j]) for i,j in zip(s,perm))
        loop=sum(c[i,i] for i in range(n))
        totals[0]+=loop
        totals[1]+=Q(sum(z*(z-1)//2 for (i,j),z in c.items() if i!=j),k)
        totals[2]+=Q(sum(c[i,j]*c[j,i] for i in range(n) for j in range(i+1,n)),k)
        if loop: continue
        occup=[c[i,j]+c[j,i] for i in range(n) for j in range(i+1,n)]
        if max(occup, default=0)>k: continue
        g+=Q(math.prod(fac(k)//fac(k-x) for x in occup),k**N)
    alpha=[x*(x-1) for x in W]; beta=[x*(x-1) for x in L]; gamma=[x*y for x,y in zip(W,L)]
    ex=(Q(sum(gamma),N),
        Q(sum(alpha)*sum(beta)-sum(a*b for a,b in zip(alpha,beta)),2*k*N*(N-1)),
        Q(sum(gamma)**2-sum(c*c for c in gamma),2*k*N*(N-1)))
    assert tuple(x/fac(N) for x in totals)==ex
    count=g*k**N/math.prod(fac(z) for z in W+L)
    assert count==count_orientation_table(W,L,k)
    print(f'   k={k} W={W} L={L} stub_matchings={fac(N)}: expected defects={tuple(map(str,ex))}; P(valid)={g/fac(N)}; schedules={count}')

def approx(R,k=2,n=12):
    # Numerical illustration only, non-certified. 3-1-0; no loss of precision in finite integer checks.
    getcontext().prec=55
    D=Decimal
    vals=[(x,2*x-R,D(fac(x)*fac(2*x-R))) for x in range((R+1)//2,70)]
    def calc(z):
        arr=[z**x/c for x,y,c in vals]; F=sum(arr)
        return F, [a/F for a in arr]
    def mean(z):
        F,p=calc(z)
        return sum(x*a for a,(x,_,_) in zip(p,vals))
    lo=D(0); hi=D(1)
    while mean(hi)<R: hi*=2
    for _ in range(170):
        mid=(lo+hi)/2
        if mean(mid)>R: hi=mid
        else: lo=mid
    t=(lo+hi)/2; F,p=calc(t)
    a=sum(q*x*(x-1) for q,(x,y,_) in zip(p,vals)); b=sum(q*y*(y-1) for q,(x,y,_) in zip(p,vals))
    c=sum(q*x*y for q,(x,y,_) in zip(p,vals)); var=sum(q*(x-R)**2 for q,(x,y,_) in zip(p,vals))
    lam=c/R+(a*b+c*c)/(2*k*R*R)
    growth=F/t**R
    val=D(fac(n*R))*D(k)**(n*R)*growth**n*(-lam).exp()/(D(2)*D('3.14159265358979323846264338327950288419716939937510')*n*var).sqrt()
    return [t,var,lam,growth,next(q for q,(x,y,_) in zip(p,vals) if x==R), val]

def main():
    arg=argparse.ArgumentParser()
    arg.add_argument('--baseline', type=Path,default=None)
    b=arg.parse_args().baseline
    print('Python',platform.python_version())
    print('1. Direct trinary-fixture enumerator vs independent integer orientation tables.')
    tests=0; cases=0
    for n,k,w,d in [(n,k,w,d) for n in (2,3,4) for k,w,d in ((1,3,1),(2,3,1),(1,4,1),(1,5,2),(1,7,2))]:
        h=direct(n,k,w,d); lo=k*(n-1)*d; hi=w*k*(n-1)//2
        for P in range(lo,hi+1):
            assert h[P]==finite_profile_count(n,k,w,d,P-lo),(n,k,w,d,P)
            cases+=1
        if w==3 and d==1:
            assert cycles(n,k)==h[lo+1]
        tests+=1
    print(f'   {tests} league rules/team counts; {cases} score slices PASS (including zero slices).')
    print('2. Exhaustive directed stub bijections, exact slot acceptance and three collision means:')
    for W,L,k in [((1,1,1),(1,1,1),2),((1,1,1,1),(1,1,1,1),1),((2,2,2),(2,2,2),2),((1,2,3),(0,2,4),2)]:
        stub_test(W,L,k)
    print('3. Original double-leg R=1 exact cycle formula:')
    for n in range(1,15):
        print(f'   n={n:2d} R=1 : {cycles(n,2)}')
    if b is not None:
        ss=b/'A1_Score_Histogram'
        ref={}
        for line in (ss/'leg_hist.log').read_text().splitlines():
            n,P,z=map(int,line.split())
            if P==2*(n-1)+1: ref[n]=z
        ref12={int(r['common_score'])-22:int(r['exact_count']) for r in csv.DictReader((ss/'score_distribution.csv').open())}
        ref[12]=ref12[1]
        for n,z in ref.items(): assert z==cycles(n,2)
        print(f'   matched frozen V4 leg_hist.log / score_distribution.csv for n={sorted(ref)}')
    print('4. Fixed-R asymptotic diagnostics (approximations, NOT certified finite-n bounds).')
    for R in (2,3,4):
        t,var,lam,g,pr,v=approx(R)
        print(f'   R={R} tau={t:.10f} Var(W)={var:.10f} lambda={lam:.10f} growth=F/tau^R={g:.10g} Pr_tilt(W=R)={pr:.10f}')
        if b: print(f'       n=12: exact/fixed-R-leading={Decimal(ref12[R])/v:.10f}')
    print('PASS: finite exact counts, exact defect first moments and exact R=1 cycle extraction.')
if __name__=='__main__': main()
