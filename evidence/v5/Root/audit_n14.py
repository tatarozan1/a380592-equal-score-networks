"""Independent ordinary-sum polynomial mass audit and CRT reconstruction.
Run after the 701 exact L39 shard receipts complete. No new transform evaluation.
Checks full group witnesses, including mod 4 and mod 9, plus optional
completed L41 four-field result. Uses different integer count DP from A1's
cyclic recursion, and does not trust a file's claimed representative/mass.
"""
import json,math,re,hashlib,sys
from pathlib import Path
from functools import cache
H=Path(__file__).resolve().parents[1]
n,L=14,39
p=[v for v in range(32767,2,-1) if (v-1)%(n*L)==0 and all(v%d for d in range(2,math.isqrt(v)+1))][:18]
assert len(p)==18 and len(set(p))==18
@cache
def ordinary_multisets(lo,k):
 # coefficient of [z^k] prod_{j>=lo}(1-z X^j)^-1, retaining ordinary degree
 ar=[[0]*(k*(L-1)+1) for _ in range(k+1)];ar[0][0]=1
 for j in range(lo,L):
  for s in range(1,k+1):
   for m in range(j,s*(L-1)+1):ar[s][m]+=ar[s-1][m-j]
 return ar[k]
@cache
def ordinary_words(lo,k):
 # ordinary polynomial convolution, by sliding-window prefix sums of coefficients
 from itertools import accumulate
 f=[1]
 for _ in range(k):
  pref=[0,*accumulate(f)];size=len(f)
  f=[pref[min(size,max(0,s-lo+1))]-pref[min(size,max(0,s-(L-1)))] for s in range(size+L-1)]
 return f
def section(ar,residue):return sum(ar[residue%L::L])
def expected(a,b):
 nt=section(ordinary_multisets(b,n-2),-a-b)
 if a==b:
  m=section(ordinary_words(a,n),0)-section(ordinary_words(a+1,n),0)-n*section(ordinary_words(a+1,n-1),-a)
 else:
  m=n*(section(ordinary_words(b,n-1),-a)-section(ordinary_words(b+1,n-1),-a))
 assert (nt==0)==(m==0)
 return nt,m
checks={};sums=dict.fromkeys(p,0);total=mass=0
for a in range(L):
 for b in range(a,L):
  c,m=expected(a,b)
  if not c:continue
  f=H/'A1/L39_shards'/f'a{a:02}_b{b:02}.log'
  assert f.is_file(), f
  lines=f.read_text().splitlines()
  meta=dict(x.split('=') for x in lines[0].split())
  assert tuple(int(meta[k]) for k in ('n','L','first','second','complete','leaves','mass'))==(n,L,a,b,1,c,m),(a,b,meta,c,m)
  rows=dict(tuple(map(int,l.split())) for l in lines[1:])
  assert len(lines)==19 and set(rows)==set(p) and all(0<=v<q for q,v in rows.items())
  for q,v in rows.items():sums[q]=(sums[q]+v)%q
  total+=c;mass+=m;checks[f.name]=hashlib.sha256(f.read_bytes()).hexdigest()
assert len(checks)==701 and total==math.comb(L+n-1,n)//L==45358111400 and mass==L**13
assert set(checks)=={f.name for f in (H/'A1/L39_shards').glob('*.log')}
bound=int(re.search(r'best weighted block: ([0-9]+) bits=',(H/'A6/bound14.log').read_text()).group(1))
corr=14*13*31941407692847758201303724506112
m=math.prod(p[:17]);assert m>bound
r=0
for q in p[:17]:
 z=m//q;r+=(sums[q]-corr)%q*z*pow(z,-1,q)
ans=r%m;assert 0<ans<=bound and all(ans%q==(sums[q]-corr)%q for q in p)
prod=json.loads((H/'A1/EXACT14.json').read_text());assert int(prod['exact'])==ans
group={}
for line in (H/'A2/prime-witnesses.txt').read_text().splitlines():
 x=re.search(r'p=(\d+).*?total=(\d+)',line);assert x
 q,z=map(int,x.groups());assert ans%q==z;group[q]=z
for q,fn in [(4,'general14mod4.log'),(9,'general14mod9.log'),(25,'n14mod25.log'),(49,'n14mod49.log')]:
 z=(H/'A2'/fn).read_text().splitlines()
 if not z[-1].startswith('total '):
  assert q==25;continue
 rows=[int(l.split()[-1]) for l in z[1:-1]]
 assert len(rows)==14
 a=int(z[-1].split()[1]);assert a==sum(rows)%q==ans%q;group[q]=a
z=json.loads((H/'A2/L41_four/status.json').read_text())
l41={}
if z.get('state')=='complete_congruence':
 assert z['completed_shards']==z['total_shards']==775 and int(z['completed_mass'])==41**13
 l41={int(q):int(v) for q,v in z['totals_mod_p'].items()};assert all(ans%q==v for q,v in l41.items())
print(json.dumps(dict(result=str(ans),shards=len(checks),reps=total,labelled_mass=str(mass),CRT17_product=str(m),upper_bound=str(bound),holdout_prime=p[-1],holdout_residue=ans%p[-1],group_witnesses=group,L41_complete_four_prime_checks=l41,L41_state=z['state']),indent=2))
