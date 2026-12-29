"""Independent integer evaluation of the seven-fixed-singletons axis. No C++ kernel."""
from collections import Counter
from math import factorial,comb
from itertools import product
from functools import lru_cache
from pathlib import Path
from witness_audit import fixed_orbit_poly

p=7;n=14
games=((3,0),(1,1),(0,3))
pair=Counter((x+u,y+v) for (x,y),(u,v) in product(games,repeat=2))
pair=sorted((x,y,z) for (x,y),z in pair.items())

@lru_cache(None)
def count(v):
  m=len(v); mx=6*(m-1)
  if m<=1:return int(v==(0,) or not v)
  if v[0]<0 or v[-1]>mx or sum(v)>3*m*(m-1) or sum(v)<2*m*(m-1):return 0
  if any(sum(v[:k])<2*k*(k-1) or sum(v[-k:])>3*k*(k-1)+6*k*(m-k) for k in range(1,m+1)):return 0
  # No grouping of equal target classes. Complete the labelled row literally.
  pivot=min(range(m),key=lambda i:min(v[i],mx-v[i]));t=v[pivot];w=v[:pivot]+v[pivot+1:]
  def sub(i,L,vec):
    if i==len(w):return count(tuple(sorted(vec))) if L==0 else 0
    if L<0 or L>6*(len(w)-i):return 0
    return sum(z*sub(i+1,L-x,vec+[w[i]-y]) for x,y,z in pair if x<=L and 0<=w[i]-y<=mx-6)
  return sub(0,t,[])

def comp(k,h):
  if k==1:yield (h,);return
  for i in range(h+1):
    for c in comp(k-1,h-i):yield (i,)+c

def inner():
  S={(i,j) for i in range(p) for j in range(p) if i!=j}; h={0:1}
  while S:
    i,j=min(S);orb={((i+s)%p,(j+s)%p) for s in range(p)};S-=orb
    f=Counter(sum((i==0)*a+(j==0)*b for i,j in orb) for a,b in games)
    g=Counter()
    for u,b in h.items():
      for v,d in f.items():g[u+v]+=b*d
    h=g
  assert sum(h.values())==3**(p-1)
  return h

def run():
 I=inner(); H=fixed_orbit_poly(p,True);K=fixed_orbit_poly(p,False)
 B=Path(__file__).resolve().parents[1]/'A2'/'n14mod49.log'
 ref={u[0]:u for l in B.read_text().splitlines() if l and l[0].isdigit() for u in [list(map(int,l.split()))]}
 ans=0
 for P in range(26,40):
  ax=0
  for c in comp(len(pair),p):
    h=P-sum(h*x for h,(x,_,_) in zip(c,pair))
    if h not in I:continue
    v=tuple(sorted(P-p*y for h,(_,y,z) in zip(c,pair) for j in range(h)))
    if v[0]<0 or v[-1]>6*(p-1):continue
    W=factorial(p)
    for h in c:W//=factorial(h)
    for h,(_,_,z) in zip(c,pair):W*=z**h
    ax+=I[P-sum(h*x for h,(x,_,_) in zip(c,pair))]*W*count(v)
  diag=H.get((P,P),0);whole=K.get((P,P),0)
  z=(2*ax+6*diag-7*whole)%49
  assert [ax%49,diag%49,whole%49,z]==ref[P][1:],(P,ax%49,z,ref[P])
  ans+=z; print('P',P,'exact axis fixed population',ax,'other columns/combined',diag%49,whole%49,z,'PASS',flush=True)
 print('independent 14-bin n14 mod49 =',ans%49,'integer score DP memo',count.cache_info(),flush=True)
if __name__=='__main__':run()
