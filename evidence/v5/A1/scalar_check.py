"""A second arithmetic representation for three NONEMPTY 14-team sub-shards.
Only a small arithmetic/normalization crosscheck, not a second full 14-team count."""
from itertools import combinations_with_replacement, combinations
from collections import Counter
from math import factorial,prod
from run import count,decode,expected,primes,base
def root(q,k):
 # Fundamental order by exhaustive multiplicative order, independent from production's lift.
 for a in range(2,q):
  if pow(a,k,q)==1 and all(pow(a,j,q)!=1 for j in range(1,k) if k%j==0):return a
 raise ValueError((q,k))
n,l=14,39
def result(a,b):
 rr,c,m,t=decode(count(n,l,a,b),(n,l,a,b),expected(a,b))
 sols=[(a,b)+s for s in combinations_with_replacement(range(b,l),n-2) if (a+b+sum(s))%l==0]
 assert len(sols)==c
 ps=list(rr);sel=[ps[0],ps[8],ps[-1]]
 for q in sel:
  w0,e=root(q,l),root(q,n);acc=0
  # A labelled prefix weights particular phase indices: replacing the named primitive
  # L-th root permutes shards. Recover production's phase indexing, not its arithmetic.
  w=next(z for a0 in range(2,q) if (z:=pow(a0,(q-1)//l,q)) and pow(z,l,q)==1 and all(pow(z,j,q)!=1 for j in range(1,l) if l%j==0))
  assert w in (pow(w0,t,q) for t in range(1,l) if __import__('math').gcd(t,l)==1)
  for z in sols:
   mult=factorial(n)//prod(factorial(t) for t in Counter(z).values())
   for h in range(n):
    v=[pow(e,h,q)*pow(w,t,q)%q for t in z]
    prodz=1
    for x,y in combinations(v,2):prodz=prodz*pow(x**3+y**3+x*y,2,q)%q
    acc+=mult*prodz
  assert acc*pow(n*l**(n-1),-1,q)%q==rr[q],(a,b,q)
 print('PASS n=14 explicit labelled permutation-weight arithmetic versus SIMD; prefix',a,b,'representatives',c,'labelled mass',m,'primes',*sel,flush=True)
for a,b in ((3,35),(8,35),(21,34)):result(a,b)
