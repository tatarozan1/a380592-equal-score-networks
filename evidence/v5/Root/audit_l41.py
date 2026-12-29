"""Independent ordinary-sum check of correction-free L41 four-prime witness.
On partial data verifies only completed shards; does not claim a congruence.
"""
from pathlib import Path
import json,math
from itertools import accumulate
from functools import cache
H=Path(__file__).resolve().parents[1]; n,L=14,41; P=[65437,60271,59123,58549]
assert all((p-1)%(n*L)==0 and all(p%d for d in range(2,math.isqrt(p)+1)) for p in P)
@cache
def multisets(lo,k):
 ar=[[0]*(k*(L-1)+1) for _ in range(k+1)];ar[0][0]=1
 for j in range(lo,L):
  for s in range(1,k+1):
   for t in range(j,s*(L-1)+1):ar[s][t]+=ar[s-1][t-j]
 return ar[k]
@cache
def words(lo,k):
 f=[1]
 for _ in range(k):
  a=[0,*accumulate(f)];sz=len(f)
  f=[a[min(sz,max(0,s-lo+1))]-a[min(sz,max(0,s-(L-1)))] for s in range(sz+L-1)]
 return f
def sel(a,r):return sum(a[r%L::L])
def sizes(x,y):
 a=sel(multisets(y,n-2),-x-y)
 b=(sel(words(x,n),0)-sel(words(x+1,n),0)-n*sel(words(x+1,n-1),-x)) if x==y else n*(sel(words(y,n-1),-x)-sel(words(y+1,n-1),-x))
 assert (a>0)==(b>0)
 return a,b
sums=dict.fromkeys(P,0); c=m=pc=pm=done=k=0;observed=set()
for x in range(L):
 for y in range(x,L):
  a,b=sizes(x,y)
  if not a:continue
  c+=a;m+=b;k+=1
  f=H/'A2/L41_four'/f'{x:02}_{y:02}.log'
  if not f.is_file():continue
  s=f.read_text().splitlines()
  t=dict(x.split('=') for x in s[0].split())
  assert [int(t[j]) for j in ('n','L','first','second','complete','leaves','mass')]==[n,L,x,y,1,a,b],(f,a,b,t)
  d=dict(tuple(map(int,l.split())) for l in s[1:])
  assert len(s)==5 and set(d)==set(P) and all(0<=z<q for q,z in d.items())
  for q,z in d.items():sums[q]=(sums[q]+z)%q
  done+=1;pc+=a;pm+=b;observed.add(f.name)
assert k==775 and c==math.comb(L+n-1,n)//L==79155435870 and m==L**13
assert set(f.name for f in (H/'A2/L41_four').glob('[0-9][0-9]_[0-9][0-9].log'))==observed
out=dict(n=n,L=L,complete_shards=done,total_shards=k,complete_reps=pc,total_reps=c,completed_mass=str(pm),full_mass=str(m),status='partial_no_congruence')
if done==k:
 assert pc==c and pm==m
 ans=int(json.loads((H/'A1/EXACT14.json').read_text())['exact'])
 assert all(ans%q==z for q,z in sums.items())
 out.update(status='PASS_four_prime_congruence_not_full_CRT',residues=sums)
print(json.dumps(out,indent=2))
