"""Independent A2 witness/pass/endpoint-algebra regression, Python 3."""
from A1_switch_test import make, dyad
from fractions import Fraction as F
from collections import Counter
from itertools import permutations
TOTAL=0; MULTI=0
for k in (1,2,3,4,5,8):
 n=16; D=make(n,k);m=Counter(e[:2] for e in D); G=[set() for i in range(n)]
 h=Counter()
 for e,(a,b) in D.items():G[a].add(b);G[b].add(a);h[a]+=1;h[b]+=1
 T=sum(v*v for v in h.values());Z=sum(t*(t-1)//2 for t in m.values())
 assert sum(h[j]*len(G[j]) for j in range(n))<=T
 for H in (4,5,7,64*k): # heterogeneous low and high as well as canonical cutoff
  pairs=[(e,t) for e,t in permutations(D,2) if e[:2]==t[:2] and max(h[i] for i in e[:2])<=H]
  Zl=len(pairs)//2;eq=F(0); good=bad=0
  assert Z-Zl<=F(k-1,2)*sum(v for i,v in h.items() if v>H)<=F(k-1,2*H)*T
  assert all(sum(1 for e,t in pairs if i in e[:2])<=(k-1)*H for i in range(n))
  for e,t in pairs:
   a,b=D[e];G0=G[a]|G[b];assert a in G0 and b in G0
   bad0=0
   for f,(x,y) in D.items():
    if x in G0 or y in G0:bad0+=1;continue
    g=(*dyad(a,y),e[-1]); u=(*dyad(x,b),f[-1])
    D1=D.copy();del D1[e];del D1[f];assert g not in D1 and u not in D1
    D1[g]=(a,y);D1[u]=(x,b)
    # Descriptor (output; t, orientation, g, u) alone recovers initial schedule.
    aa,bb=a,b; assert t in D1 and dyad(aa,bb)==t[:2]
    aa1,yy=D1.pop(g);xx,bb1=D1.pop(u);assert (aa1,bb1)==(aa,bb)
    D1[(*dyad(aa,bb),g[-1])]=(aa,bb);D1[(*dyad(xx,yy),u[-1])]=(xx,yy)
    assert D==D1;good+=1
    if H==64*k:
        TOTAL+=1
        if m[e[:2]]>=3:MULTI+=1
   assert bad0<=sum(h[j] for j in G0);bad+=bad0
  assert good+bad==4*n*Zl and bad<=(k-1)*H*T
  assert sum(2*h[a]*h[b] for a,b in D.values() if max(h[a],h[b])<=H)<=H*T
 print(f'k={k}: exclusion, weighted high pairs, inverse, and endpoint inequalities PASS')
print(f'{TOTAL} exact A2-policy inverse replays, including {MULTI} on m>=3')
assert F(5,2)-F(279,32)*F(3,10)==-F(37,320)
assert F(4*948-84,13*948+36)==F(3,10)
assert 10*72**2-734*72+1116==108
for n in (72,73,500,10000):
 assert (2-F(8,n-1)-9*F(4*n-84,13*n+36))==-F(10*n*n-734*n+1116,(n-1)*(13*n+36))
assert 20*72-724>0
print('2048k^2 and single-round n=72 rational arithmetic PASS')
