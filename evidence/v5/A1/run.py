"""Offline n=14 exact sports count. Resume by re-running; refuse inconsistent shards."""
from pathlib import Path
import argparse, subprocess, re, json, os, threading, datetime, time, sys, math
from concurrent.futures import ThreadPoolExecutor,as_completed
from functools import cache
from fractions import Fraction
from hashlib import sha256
from math import prod,comb,isqrt
base=Path(__file__).resolve().parent
N,L,K=14,39,18
def primes(n,l):
 return [p for p in range(32767,2,-1) if (p-1)%(n*l)==0 and all(p%i for i in range(2,isqrt(p)+1))][:K]
def conv(arr,l,x):return [sum(arr[(r-j)%l] for j in x) for r in range(l)]
@cache
def ordered(k,lo):
 if not k:return [1]+[0]*(L-1)
 return conv(ordered(k-1,lo),L,range(lo,L))
@cache
def sorted_dp(k,lo):
 if not k:return [1]+[0]*(L-1)
 if lo==L:return [0]*L
 q=sorted_dp(k,lo+1); h=sorted_dp(k-1,lo);return [a+h[(r-lo)%L] for r,a in enumerate(q)]
def expected(a,b):
 cnt=sorted_dp(N-2,b)[(-a-b)%L]
 if a==b: mass=ordered(N,a)[0]-ordered(N,a+1)[0]-N*ordered(N-1,a+1)[(-a)%L]
 else:mass=N*(ordered(N-1,b)[(-a)%L]-ordered(N-1,b+1)[(-a)%L])
 return cnt,mass
def bound():
 out=N;pol=[1]
 for d in range(1,2*N-1):
  q=[0]*(len(pol)+3)
  for i,z in enumerate(pol):
   for t in [0,1,3]: q[i+t]+=z
  pol=q
  if not d%2:out*=max(pol)
 return out
def crt(rr):
 a=0;m=1
 for p,v in rr.items():a+=m*((v-a)*pow(m,-1,p)%p);m*=p
 return a,m
prov=re.compile(r'n=(\d+) L=(\d+) first=(-?\d+) second=(-?\d+) complete=(\d+) leaves=(\d+) mass=(\d+) seconds=([\d.]+)')
def decode(data,pars,expected_count=None):
 lines=data.splitlines(); match=prov.fullmatch(lines[0]);assert match,lines[0]
 n,l,a,b,ok,c,m=map(int,match.groups()[:-1]);assert (n,l,a,b,ok)==(*pars,1),(pars,lines[0])
 if expected_count is not None:assert (c,m)==expected_count,(pars,(c,m),expected_count)
 rr=list(map(lambda line:tuple(map(int,line.split())),lines[1:]));assert len(rr)==K and [p for p,v in rr]==primes(n,l) and all(0<=v<p for p,v in rr)
 return dict(rr),c,m,float(match.group(8))
def count(n,l,a=-1,b=-1):
 return subprocess.check_output([str(base/'v5_small'),str(n),str(l),str(K),'0',str(a),str(b),'0'],text=True)
def test():
 for n,l,true,corr in ((4,9,1083,4*3*2),(4,11,1083,0),(8,21,3439079361325736243,8*7*1375952),(8,23,3439079361325736243,0)):
  rr,c,m,t=decode(count(n,l),(n,l,-1,-1),(comb(l+n-1,n)//l,l**(n-1)))
  assert all((true+corr)%p==v for p,v in rr.items())
  print("PASS",n,l,"18 residues, leaves",c,"mass",m,"raw",true+corr,flush=True)
 p=primes(N,L);assert len(p)==K and prod(p)>bound()
 tasks=[(a,b,*expected(a,b)) for a in range(L) for b in range(a,L)]
 assert sum(x[2] for x in tasks)==comb(L+N-1,N)//L==45358111400
 assert sum(x[3] for x in tasks)==L**(N-1)==482880748567480579719
 print('PASS n14 expected orbit and labelled mass, fields',p,'product',prod(p),'bound',bound(),flush=True)
 return tasks
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--workers',default=5,type=int);ap.add_argument('--test',action='store_true');ap.add_argument('--verify-only',action='store_true');args=ap.parse_args()
 tasks=test()
 if args.test:return
 result=base/'L39_shards';result.mkdir(exist_ok=True)
 pp=primes(N,L);sums={p:0 for p in pp};total=sum(x[2] for x in tasks)
 def path(a,b):return result/f'a{a:02}_b{b:02}.log'
 def job(x):
  a,b,c,m=x;dst=path(a,b)
  if not dst.exists():
   if args.verify_only:return None
   data=count(N,L,a,b);decode(data,(N,L,a,b),(c,m));tmp=dst.with_suffix('.tmp');tmp.write_text(data);tmp.replace(dst)
  return decode(dst.read_text(),(N,L,a,b),(c,m))
 tasks=[x for x in tasks if x[2]];tasks.sort(key=lambda x:(not path(x[0],x[1]).is_file(),-x[2]))
 # One early medium-sized shard gives a real non-pilot checkpoint while largest run.
 if len(tasks)>6 and not any(path(x[0],x[1]).exists() for x in tasks):
  j=min(range(len(tasks)),key=lambda i:abs(tasks[i][2]-5000000));tasks.insert(0,tasks.pop(j))
 print('TASKS',len(tasks),'orbits',total,'shards ordered largest first; one quick checkpoint',flush=True)
 cc=mm=done=0;elapsed=0.0
 def status():
  st=dict(n=N,L=L,complete_shards=done,total_shards=len(tasks),complete_reps=cc,total_reps=total,labelled_mass=str(mm),total_mass=str(L**(N-1)),kernel_seconds=round(elapsed,5),utc=datetime.datetime.now(datetime.timezone.utc).isoformat());tmp=base/'status.tmp';tmp.write_text(json.dumps(st,indent=2)+'\n');tmp.replace(base/'status.json')
 status()
 with ThreadPoolExecutor(args.workers) as ex:
  fs={ex.submit(job,x):x for x in tasks}
  for f in as_completed(fs):
   r=f.result()
   if r is None:continue
   rr,c,m,t=r
   for p in pp:sums[p]=(sums[p]+rr[p])%p
   cc+=c;mm+=m;elapsed+=t;done+=1;status()
   if done<=5 or done%25==0 or done==len(tasks):print('CHECKPOINT',done,'/',len(tasks),cc,'/',total,round(100*cc/total,3),'%',flush=True)
 if done!=len(tasks):
  print('PARTIAL; no A14 integer, use python3 run.py --workers 5 to resume',flush=True);return
 assert cc==total and mm==L**(N-1)
 vals=(base.parent/'A6/no_draw.log').read_text()
 v=next(int(s.split()[1]) for s in vals.splitlines() if s.split()[:1]==['12']);assert v==31941407692847758201303724506112
 corr=N*(N-1)*v;rr={p:(sums[p]-corr)%p for p in pp};answer,product=crt(rr)
 assert product>bound()>=answer>0;assert all(answer%p==w for p,w in rr.items())
 out=dict(n=N,L=L,exact=str(answer),correction=str(corr),upper_bound=str(bound()),eligible_primes=pp,prime_product=str(product),raw_residues=sums,corrected_residues=rr,complete_shards=done,representatives=cc,labelled_mass=str(mm),v5_source_sha=sha256((base/'v5_small.cpp').read_bytes()).hexdigest())
 (base/'EXACT14.json').write_text(json.dumps(out,indent=2)+'\n');print('COMPLETE A14',answer,flush=True)
if __name__=='__main__':main()
