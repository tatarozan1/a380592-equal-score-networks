#!/usr/bin/env python3
"""Exact regular (2-in,2-out) decisive schedule counts, then strong count by assembly.
Python stdlib. Tiny state-space DP for up to 12 teams; no production Fourier work.
"""
from functools import cache
from collections import Counter
from math import comb,factorial
from itertools import combinations
from fractions import Fraction
import argparse
@cache
def options(k,h,w,l,maxa,maxb):
    # a wins by focal over opponent, b wins by opponent over focal.
    edges=[(a,b,factorial(k)//(factorial(a)*factorial(b)*factorial(k-a-b)))
           for a in range(min(k,l,maxa)+1) for b in range(min(k-a,w,maxb)+1)
           if a+b]
    out=[]
    def visit(i,left,aa,bb,states,weight):
        if i==len(edges):
            out.append((aa,bb,tuple(sorted(states+[(w,l)]*left)),weight));return
        a,b,mu=edges[i]
        lim=min(left,(maxa-aa)//a if a else left,(maxb-bb)//b if b else left)
        for z in range(lim+1):
            visit(i+1,left-z,aa+a*z,bb+b*z,states+[(w-b,l-a)]*z,weight*comb(left,z)*mu**z)
    visit(0,h,0,0,[],1)
    return out
@cache
def count(k,state):
    n=len(state)
    if not n:return 1
    if sum(w for w,l in state)!=sum(l for w,l in state):return 0
    if any(max(w,l)>k*(n-1) or w+l>k*(n-1) for w,l in state):return 0
    w,l=min(state,key=lambda x:(sum(x),x))
    groups=list(Counter(state).items())
    groups=tuple((z[0],z[1],m-(z==(w,l))) for z,m in groups if m-(z==(w,l))>0)
    def visit(i,aa,bb,st,coef):
        if i==len(groups):
            if (aa,bb)!=(w,l):return 0
            return coef*count(k,tuple(sorted(st)))
        x,y,h=groups[i]
        return sum(visit(i+1,aa+a,bb+b,st+s,coef*d) for a,b,s,d in options(k,h,x,y,w-aa,l-bb))
    return visit(0,0,0,(),1)

def literal(n,k):
    games=[(i,j) for i,j in combinations(range(n),2) for _ in range(k)]
    w=[0]*n;l=[0]*n;g=[]
    counts=[0,0]
    def f(t):
        if t==len(games):
            if any(x!=2 for x in w+l):return
            counts[0]+=1
            parent=list(range(n))
            def find(i):
                while i!=parent[i]:i=parent[i]
                return i
            for i,j in g:parent[find(i)]=find(j)
            counts[1]+=len({find(i) for i in range(n)})==1
            return
        i,j=games[t];f(t+1)
        for a,b in ((i,j),(j,i)):
            if w[a]>=2 or l[b]>=2:continue
            w[a]+=1;l[b]+=1;g.append((a,b));f(t+1);g.pop();w[a]-=1;l[b]-=1
    f(0)
    return counts

def main():
    p=argparse.ArgumentParser();p.add_argument('--max-n',type=int,default=12);p.add_argument('--k',type=int,default=2);args=p.parse_args()
    k=args.k;N=args.max_n
    a=[1];c=[0]
    for n in range(1,N+1):
        a.append(count(k,((2,2),)*n))
        c.append(a[n]-sum(comb(n-1,j-1)*c[j]*a[n-j] for j in range(1,n)))
        assert 0<=c[n]<=a[n]
        if (k==2 and n<=4) or (k==1 and n<=5):
            assert literal(n,k)==[a[n],c[n]]
        print(n,a[-1],c[-1],flush=True)
    print('literal small cases + assembly PASS',count.cache_info())
    if k==2 and N>=12:
        assert a[4]==c[4]==822
        t=484975117503418379523400
        print('n12 fixed R2 total',t,'strong count',c[12], 'probability', float(Fraction(c[12],t)))
if __name__=='__main__':main()
