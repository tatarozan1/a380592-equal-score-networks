#!/usr/bin/env python3
"""Count labelled double-fixture leagues with no draws and equal scores. stdlib only."""
from functools import lru_cache
from collections import Counter
from itertools import combinations,product
from math import comb
import time

@lru_cache(maxsize=None)
def wins(v):
    n=len(v)
    if n<2: return int(not v or v==(0,))
    if v[0]<0 or v[-1]>2*(n-1) or sum(v)!=n*(n-1): return 0
    # Every subset U internally distributes |U|(|U|-1) wins.
    if any(sum(v[:k])<k*(k-1) for k in range(2,n)): return 0
    goal=v[0]
    groups=list(Counter(v[1:]).items()); targetmax=2*(n-2)
    def visit(g,left,rem,vec):
        if g==len(groups):
            return 0 if left else wins(tuple(sorted(vec)))
        k,h=groups[g]; rem-=h; total=0
        for b in range(h+1):
            for c in range(h-b+1):
                # a sweep by opponent, b split, c sweep by focal team
                a=h-b-c
                l=left-b-2*c
                if not 0<=l<=2*rem: continue
                if (a and not 0<=k-2<=targetmax) or (b and not 0<=k-1<=targetmax) or (c and not 0<=k<=targetmax): continue
                ways=comb(h,b)*comb(h-b,c)*(1<<b)
                total+=ways*visit(g+1,l,rem,vec+[k-2]*a+[k-1]*b+[k]*c)
        return total
    return visit(0,goal,n-1,[])

def enumerate_tapes(n):
    edges=tuple(combinations(range(n),2))*2
    out=Counter()
    for tape in product((0,1),repeat=len(edges)):
        score=[0]*n
        for edge,b in zip(edges,tape): score[edge[b]]+=1
        out[tuple(score)]+=1
    # Certify every *labelled* attainable profile for n<=4, not just its center.
    for v,z in out.items(): assert wins(tuple(sorted(v)))==z,(n,v,z)
    return out[(n-1,)*n]
if __name__=='__main__':
    for n in range(1,5): print('full labelled brute profiles PASS',n,enumerate_tapes(n),flush=True)
    for n in range(1,13):
        t=time.monotonic(); z=wins((n-1,)*n)
        print(f'{n:2}  {z}  states={wins.cache_info().currsize}  elapsed={time.monotonic()-t:.3f}s',flush=True)
