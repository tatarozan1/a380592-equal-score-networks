"""One-worker complete L=41 four-field witness. Cron-safe restart, exact per-shard masses."""
from pathlib import Path
import argparse,os,fcntl,itertools,time,json,math,datetime,subprocess
from functools import lru_cache
R=Path(__file__).resolve().parent;N,L=14,41;P=[65437,60271,59123,58549]
parser=argparse.ArgumentParser();parser.add_argument('--run',action='store_true');parser.add_argument('--pilot-shard',action='store_true');a=parser.parse_args()
directory=R/'L41_four'
if a.run or a.pilot_shard:
 directory.mkdir(exist_ok=True)
 lock=(directory/'writer.lock').open('a');fcntl.flock(lock,fcntl.LOCK_EX)  # serialize and then reread

# dp[lo][m][r] with unordered and ordered tuple counts. Multiplicity recursion and cyclic polynomial powers.
def tables():
 d=[[0]*L for k in range(N-1)];d[0][0]=1;un={L:d[-1][:]};od={}
 for lo in reversed(range(L+1)):
  x=[1]+[0]*(L-1)
  for m in range(1,N+1):
   x=[sum(x[(r-i)%L] for i in range(lo,L)) for r in range(L)]
   if m>=N-1:od[lo,m]=x
  if lo==L:continue
  for m in range(1,N-1):
   for r in range(L):d[m][r]+=d[m-1][(r-lo)%L]
  un[lo]=d[-1][:]
 return un,od
un,od=tables();sh={}
for x in range(L):
 for y in range(x,L):
  reps=un[y][(-x-y)%L]
  if x==y:mass=od[x,N][0]-od[x+1,N][0]-N*od[x+1,N-1][-x%L]
  else:mass=N*(od[y,N-1][-x%L]-od[y+1,N-1][-x%L])
  assert (not mass)==(not reps)
  if reps:sh[x,y]=reps,mass
assert sum(i for i,j in sh.values())==math.comb(L+N-1,N)//L and sum(j for i,j in sh.values())==L**(N-1)
def parse(txt,f):
 lines=txt.splitlines();d=dict(x.split('=') for x in lines[0].split())
 assert (int(d['n']),int(d['L']),int(d['first']),int(d['second']),int(d['complete']))==(N,L,*f,1)
 assert (int(d['leaves']),int(d['mass']))==sh[f],(f,d,sh[f])
 assert len(lines)==5;rr=dict(tuple(map(int,l.split())) for l in lines[1:]);assert set(rr)==set(P) and all(0<=pr<p for p,pr in rr.items())
 return rr,float(d['seconds'])
def path(f):return directory/('%02d_%02d.log'%f)
def atomic(fn,data):t=fn.with_suffix('.tmp');t.write_text(data);os.replace(t,fn)
done={};secs=0
for f in sh:
 if path(f).exists():rr,s=parse(path(f).read_text(),f);done[f]=rr;secs+=s
def status():
  z=dict(n=N,grid=L,moduli=P,total_shards=len(sh),completed_shards=len(done),total_reps=sum(i for i,j in sh.values()),complete_reps=sum(sh[f][0] for f in done),
       total_labelled_mass=str(L**(N-1)),completed_mass=str(sum(sh[f][1] for f in done)),kernel_seconds=round(secs,4),
       state='complete_congruence' if len(done)==len(sh) else 'partial_no_congruence',utc=datetime.datetime.now(datetime.timezone.utc).isoformat())
  if len(done)==len(sh):z['totals_mod_p']={p:sum(rr[p] for rr in done.values())%p for p in P}
  return z
def one(f):
 txt=subprocess.check_output([str(R/'n14_l41'),str(N),str(L),'4','0',str(f[0]),'0',str(f[1])],text=True)
 vv,sec=parse(txt,f);atomic(path(f),txt);done[f]=vv;return sec
if a.pilot_shard and (36,36) not in done:secs+=one((36,36))
if a.run:
 while len(done)<len(sh):
  # Obtain a real nontrivial receipt right away; follow with expensive shards.
  rem=[f for f in sh if f not in done]
  f=(min(rem,key=lambda f:abs(sh[f][0]-1000000)) if len(done)<3 else max(rem,key=lambda f:sh[f][0]))
  secs+=one(f);atomic(directory/'status.json',json.dumps(status(),indent=2)+'\n')
if a.run or a.pilot_shard:atomic(directory/'status.json',json.dumps(status(),indent=2)+'\n')
print(json.dumps(status(),indent=2))
