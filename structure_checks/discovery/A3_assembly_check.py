#!/usr/bin/env python3
"""Tiny source-level verification of the component recurrence and exact finite examples.

No external packages or large count replay. Archived data is a losslessly selected
CSV from the frozen 3-1-0 double-round score counts (n=4..12).
"""
from pathlib import Path
from itertools import combinations
from collections import Counter
from math import comb, factorial
from fractions import Fraction as Q
import csv
R=Path(__file__).resolve().parent

def hist(n,k):
    """Literal labeled fixture assignments. Counts by excess, total and connected."""
    games=[(i,j) for i,j in combinations(range(n),2) for _ in range(k)]
    scores=[0]*n; edge=[]; a=Counter(); c=Counter()
    def dfs(t):
        if t==len(games):
            if len(set(scores))!=1:return
            r=scores[0];a[r]+=1
            parent=list(range(n))
            def find(i):
                while parent[i]!=i:i=parent[i]
                return i
            for i,j in edge:parent[find(i)]=find(j)
            if len({find(i) for i in range(n)})==1:c[r]+=1
            return
        i,j=games[t]
        dfs(t+1)
        edge.append((i,j))
        scores[i]+=2;scores[j]-=1;dfs(t+1)
        scores[i]-=3;scores[j]+=3;dfs(t+1)
        scores[i]+=1;scores[j]-=2;edge.pop()
    dfs(0)
    return a,c

def recur(a): # a[j] total, a[0]=1
    c=[0]
    for n in range(1,len(a)):
        c.append(a[n]-sum(comb(n-1,j-1)*c[j]*a[n-j] for j in range(1,n)))
    assert all(0<=c[j]<=a[j] for j in range(len(a)))
    return c

small={}
for k,bound in ((1,5),(2,4)):
    for n in range(1,bound+1):small[k,n]=hist(n,k)
    for r in range(1,5):
        a=[1]+[small[k,n][0][r] for n in range(1,bound+1)]
        c=[0]+[small[k,n][1][r] for n in range(1,bound+1)]
        assert c==recur(a),(k,r,a,c)
        m=(2*r+k-1)//k+1
        for n in range(1,bound+1):
            assert (a[n]>0)==(n>=m)==(c[n]>0)
    print('literal fixture enumeration: k=%s, n=1..%s; recurrence and feasibility PASS'%(k,bound))

data={}
with (R/'A3_fixed_score_totals.csv').open() as f:
    for row in csv.DictReader(f):
        n,r,x=[int(row[z]) for z in ('n','R','A')]
        assert (n,r) not in data
        data[n,r]=x
for n in range(4,13):
    assert {r for (nn,r) in data if nn==n}==set(range(n))
for r in range(1,13):
    a=[1]+[small[2,n][0][r] for n in range(1,4)]+[data.get((n,r),0) for n in range(4,13)]
    if (4,r) in data:assert a[4]==small[2,4][0][r]
    c=recur(a);m=r+1 # k=2
    for n in range(1,13):
        assert (a[n]>0)==(n>=m)==(c[n]>0)
        if r==1 and n>=3:assert c[n]==factorial(n-1)*2**n
        if n<2*m:assert a[n]==c[n]
    if r in (1,2,3):
        print('R=',r,'minimum component=',m)
        print('n, A_n, C_n, disconnected_count, probability, scaled disconnect')
        for n in range(4,13):
            if a[n]:
                d=a[n]-c[n];p=Q(d,a[n]);scaled=p*n**((r-1)*m)
                print(n,a[n],c[n],d,str(p),format(float(scaled),'.9g'))
        if r==2:
            assert a[3]==10 and a[6]-c[6]==1000 and a[6]==18855520
            assert a[7]-c[7]==comb(7,3)*a[3]*a[4]
            # n=7: 35 partitions into a 3-team component and 4-team component.
            assert a[7]-c[7]==287700
print('PASS actual n=4..12 stored histograms, exact component recurrence and constraints.')
