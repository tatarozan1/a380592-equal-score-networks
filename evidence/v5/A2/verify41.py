"""Portable independent L41 journal validation. No SIMD, no production total, no calls to run41.
Exact expected per-shard counts via Gaussian-binomial polynomials and bounded-composition inclusion/exclusion."""
import argparse,collections,functools,hashlib,json,math,pathlib
R=pathlib.Path(__file__).resolve().parent;d=R/'L41_four';n=14;L=41
ps=(65437,60271,59123,58549)
ap=argparse.ArgumentParser();ap.add_argument('--partial',action='store_true');args=ap.parse_args()
def binom(a,b):return math.comb(a,b) if a>=b>=0 else 0
@functools.lru_cache(None)
def gauss(W):
 k=n-2;M=k*W;g=[1]+[0]*M
 for j in range(1,k+1):
  for i in range(j,M+1):g[i]+=g[i-j]
 for j in range(W+1,W+k+1):
  for i in range(M,j-1,-1):g[i]-=g[i-j]
 assert min(g)>=0 and sum(g)==binom(k+W,k)
 return g
@functools.lru_cache(None)
def labelled(k,bottom,res):
 if bottom>=L:return 0
 width=L-bottom
 # The number of k-tuples in [bottom,L-1] with the selected sum modulo L.
 offset=(res-k*bottom)%L;mx=k*(width-1)
 return sum(sum((-1)**i*binom(k,i)*binom(z-i*width+k-1,k-1)
              for i in range(min(k,z//width)+1)) for z in range(offset,mx+1,L))
expect={}
for x in range(L):
 for y in range(x,L):
  count=sum(gauss(L-1-y)[(-x-(n-1)*y)%L::L])
  if x==y:w=labelled(n,x,0)-labelled(n,x+1,0)-n*labelled(n-1,x+1,-x)
  else:w=n*(labelled(n-1,y,-x)-labelled(n-1,y+1,-x))
  assert (count>0)==(w>0); 
  if count:expect[x,y]=count,w
assert len(expect)==775 and sum(c for c,w in expect.values())==binom(L+n-1,n)//L and sum(w for c,w in expect.values())==L**(n-1)
found={};checksums={};sums=collections.Counter()
for path in sorted(d.glob('*.log')):
 x,y=map(int,path.stem.split('_'));assert path.name==f'{x:02d}_{y:02d}.log' and (x,y) in expect and (x,y) not in found
 b=path.read_bytes();cs=hashlib.sha256(b).hexdigest();checksums[path.name]=cs;lines=b.decode().splitlines()
 hdr=dict(s.split('=') for s in lines[0].split());c,w=expect[x,y]
 assert [int(hdr[k]) for k in ['n','L','first','second','complete','leaves','mass']]==[n,L,x,y,1,c,w]
 rows=[list(map(int,line.split())) for line in lines[1:]]
 assert tuple(p for p,r in rows)==ps and all(0<=r<p for p,r in rows);found[x,y]=[r for p,r in rows]
 for p,r in rows:sums[p]+=r
if not args.partial:assert set(found)==set(expect),'grid incomplete'
full=len(found)==len(expect)
# Fixed-first tiny strata, checked before the run by independent component-level evaluations.
pilot={36:[15729,56890,56276,20088],37:[37376,12331,18225,20035],38:[61341,52256,45755,47533]}
for x,expected in pilot.items():
 sub=[f for f in expect if f[0]==x]
 if all(f in found for f in sub):
  assert [sum(found[f][i] for f in sub)%p for i,p in enumerate(ps)]==expected
# A SHA of a canonical shard-checksum list; not a mathematical proof, nor a wall-clock attestation.
H=hashlib.sha256(''.join(f'{cs}  {name}\n' for name,cs in sorted(checksums.items())).encode()).hexdigest()
out=dict(n=n,grid=L,full=full,completed_shards=len(found),total_shards=len(expect),completed_reps=sum(expect[f][0] for f in found),
 total_reps=binom(L+n-1,n)//L,completed_labelled_mass=sum(expect[f][1] for f in found),total_labelled_mass=L**(n-1),
 canonical_coverage_sha256=H)
if full:
 out.update(four_field_residues={p:sums[p]%p for p in ps},product=math.prod(ps),product_bit_length=math.prod(ps).bit_length(),
            scope='independent larger grid with four field congruences, not a second full integer reconstruction')
print(json.dumps(out,indent=2))
