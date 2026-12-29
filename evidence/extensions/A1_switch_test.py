"""Offline regression cases, not exhaustive enumeration/proof. Python stdlib."""
from fractions import Fraction as F
from itertools import combinations,permutations
from random import Random
from collections import Counter
import json

def dyad(i,j): return (min(i,j),max(i,j))
def make(n,k):
    # Reserve a dyad with up to four occupied colored slots, mixed directions.
    rng=Random(63501+k)
    w=[3,3,1,1]+[2]*(n-4)
    losses=[2*u-2 for u in w]
    for attempt in range(10000):
        D={}; a=w.copy(); b=losses.copy()
        colors=list(range(k));rng.shuffle(colors)
        for h in range(min(k,4)):
            i,j=[(0,1),(1,0)][h%2]
            D[(*dyad(i,j),colors[h])]=(i,j)
            a[i]-=1;b[j]-=1
        tails=[i for i,t in enumerate(a) for _ in range(t)]
        heads=[i for i,t in enumerate(b) for _ in range(t)]
        rng.shuffle(heads);rng.shuffle(tails)
        for i,j in zip(tails,heads):
            if i==j:break
            free=[x for x in range(k) if (*dyad(i,j),x) not in D]
            if not free:break
            x=rng.choice(free);D[(*dyad(i,j),x)]=(i,j)
        else:return D
    raise RuntimeError('fixture construction failed')

def test(n,k):
    D=make(n,k)
    ww=Counter(i for i,j in D.values());ll=Counter(j for i,j in D.values())
    assert all(2*ww[i]-ll[i]==2 for i in range(n))
    m=Counter((a,b) for a,b,x in D)
    B=sum(t*(t-1)//2 for t in m.values())
    V=sum((ww[i]-2)**2 for i in range(n))
    H=[ww[i]+ll[i] for i in range(n)]
    dis=sum(len({i,j,u,v})==4 for e,(i,j) in D.items() for f,(u,v) in D.items() if e!=f)
    assert dis==2*n*(2*n-1)-sum(t*(t-1) for t in H)+2*B
    denom=k*k*n*(n-1)*(n-2)*(n-3)//4
    c=F(dis,denom)-F(4,k*(n-1))**2
    lhs=k*k*(n-1)*(n-2)*(n-3)*c/4
    rhs=2-F(8,n-1)+F(2*B,n)-F(9*V,n);assert lhs==rhs
    inverse=set();case_counter=Counter()
    # All forward descriptors from this actual labeled schedule.
    for e,t in permutations(D,2):
        if e[:2]!=t[:2]:continue
        i,j=D[e]
        for f,(u,v) in D.items():
            if len({i,j,u,v})<4 or dyad(i,v) in m or dyad(u,j) in m: continue
            d=D.copy();del d[e];del d[f]
            g=(*dyad(i,v),e[2]); h=(*dyad(u,j),f[2]); d[g]=(i,v);d[h]=(u,j)
            assert t in d
            key=(tuple(sorted(d.items())),t,(i,j),g,h)
            assert key not in inverse;inverse.add(key)
            # Deduce i,j,u,v and the removed slot labels from descriptor alone.
            target=t[:2];forward=tuple((i,j)); assert dyad(*forward)==target
            ii,jj=forward; ii0,vv=d[g];uu,jj0=d[h]
            assert ii==ii0 and jj==jj0
            orig=d.copy(); del orig[g];del orig[h]
            orig[(*target,g[2])]=(ii,jj);orig[(*dyad(uu,vv),h[2])]=(uu,vv)
            assert orig==D
            case_counter[m[e[:2]]]+=1
    if k>=3:assert any(t>=3 and s>0 for t,s in case_counter.items())
    return dict(k=k,n=n,win_variance=repr(F(V,n)),B=B,geometry='PASS',
                marked_inverse_operations=len(inverse),by_original_occupancy=dict(sorted(case_counter.items())))
if __name__=='__main__':
    for k in [1,2,3,4,5,8]:
        print(json.dumps(test(16,k),sort_keys=True))
    assert F(2)-7*F(3,10)+F(2*288,10000)==-F(53,1250)
    assert F(4*83-84,13*83+36)>F(2,9)
    print('rational thresholds: PASS')
