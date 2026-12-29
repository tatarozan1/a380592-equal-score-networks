#!/usr/bin/env python3
"""Read-only verification of the public evidence subset (stdlib, Python >=3.9).
Run without -O/-OO. No external commands other than this Python interpreter.
"""
import argparse,ast,csv,hashlib,json,os,re,subprocess,sys
from pathlib import Path
from fractions import Fraction as F
R=Path(__file__).resolve().parent
P=argparse.ArgumentParser()
P.add_argument('--receipts',action='store_true',help='also verify all 1476 n=14 receipts for coverage, arithmetic and agreement')
P.add_argument('--manifest-only',action='store_true')
P.add_argument('--symbolic',action='store_true',help='also run both symbolic coefficient producers; requires SymPy and mpmath')
arg=P.parse_args()
def need(test,msg):
 if not test: raise SystemExit('FAIL: '+msg)
need(__debug__ and sys.version_info >= (3,9),'Use Python 3.9+ without optimization')
def sub(path,*args):
 # Child scripts intentionally use assertions. Do not inherit -O, optimization
 # environment settings, user package imports or bytecode writes.
 env={**os.environ,'PYTHONOPTIMIZE':'','PYTHONDONTWRITEBYTECODE':'1','PYTHONPATH':'','PYTHONNOUSERSITE':'1'}
 return subprocess.check_output([sys.executable,'-E','-s','-B',str(R/path),*args],cwd=R,env=env,text=True,stderr=subprocess.STDOUT)
man=R/'EVIDENCE.sha256'; files={}
for line in man.read_text().splitlines():
 h,n=line.split('  ',1)
 p=R/n; need(p.resolve().is_relative_to(R) and p.is_file() and not p.is_symlink() and n not in files,'manifest path or duplicate '+n)
 need(hashlib.sha256(p.read_bytes()).hexdigest()==h,'file missing or changed: '+n)
 files[n]=h
seen={p.relative_to(R).as_posix() for p in R.rglob('*') if p.is_file() and p!=man and '__pycache__' not in p.parts}
need(seen==set(files),'unknown or missing files in evidence directory')
print('PASS inventory and SHA-256:',len(files),'files',flush=True)
if arg.manifest_only: sys.exit(0)
cert=sub('v6/A2/certificate.py')
alt=sub('v6/A4/A2_cross_rational.py')
need('5723/204250' in cert and '5723/204250' in alt,'n=500 rational inequality')
print('PASS finite bound n>=500 (sufficient only): exact rational margin 5723/204250',flush=True)
endpoints=sub('extensions/check_endpoints.py')
need(endpoints==(R/'extensions/check_endpoints.log').read_text() and '-37/320' in endpoints and '-1/639' in endpoints,'general-k exact margins')
print('PASS independently evaluated thresholds: n>=2048 k^2 (margin -37/320), k=1 n>=72 (endpoint -1/639), k=2 n>=500',flush=True)
policy=sub('extensions/A1_crosscheck_A2.py')
# These predetermined constructed cases are fixtures, not an exhaustive count.
need('664 exact A2-policy inverse replays, including 366 on m>=3' in policy and policy==(R/'extensions/A1_crosscheck_A2.log').read_text(),'general-k inverse witness replay')
legacy=sub('extensions/A1_switch_test.py')
need(legacy==(R/'extensions/A1_switch_test.log').read_text(),'independent weaker profile-conditional switch fixture replay')
print('PASS 664 general-k witness replays including 366 with occupancy >=3; separate weaker profile-conditional fixture replays',flush=True)
external=sub('external/verify_comparison.py')
need(external==(R/'external/compare.log').read_text(),'external deposited-output comparator')
need('11/11' in external and '12/12' in external and 'sum of all 13' in external and 'n=14: separately reported total matches' in external,'pinned external comparison coverage')
print('PASS deposited-output comparison: 11/11 score cells (n=11), 12/12 (n=12), external n=13 cell sum and n=14 total',flush=True)
limit=sub('v4/Root/limit_covariance_certificate.py')
need(limit==(R/'v4/Root/limit_covariance_certificate.log').read_text(),'V4 interior sign rational certificate')
print('PASS V4 rational interior signs: residue 0 NEG, 1 NEG, 2 POS',flush=True)
sparse=sub('v5/A5/certify_sparse_signs.py','--max-r','24','--marked',str(R/'v5/A3'))
need(sparse==(R/'v5/A5/certify_sparse_signs.log').read_text(),'V5 sparse coefficient rational certificate')
print('PASS V5 sparse rational coefficient intervals R=2..24 and finite R=1 marked checks',flush=True)
def poly(text):
 # A4 and A6 labels differ; normalize only their exact rational coefficient dictionaries.
 out={}
 for line in text.splitlines():
  m=re.match(r'eps\^\s*(\d+).*?: (\{.*\})$',line)
  if m:
   d=ast.literal_eval(m.group(2));out[int(m.group(1))]={int(k):F(v) for k,v in d.items()}
 return out
e4=poly((R/'v4/A4_Analysis/edgeworth_order3.log').read_text())
e6=poly((R/'v4/A6_Independent/edgeworth3.log').read_text())
need(e4==e6 and set(e4)==set(range(7)) and sum(len(e4[k]) for k in (2,4,6))==21,'archived symbolic checks')
print('PASS archived symbolic producers: 21 exact rational coefficients agree',flush=True)
if arg.symbolic:
 x=poly(sub('v4/A4_Analysis/edgeworth_order2.py','--depth','3'))
 y=poly(sub('v4/A6_Independent/edgeworth_depth.py','3'))
 need(x==y==e4,'fresh symbolic checks')
 print('PASS freshly evaluated both symbolic coefficient producers (21 coefficients)',flush=True)

lit=sub('v6/A4/A2_cross_check.py','4')
need('822' in lit and '82/1233 EXHAUSTIVE PASS' in lit and 'descriptors verified 36' in lit,'literal fixture check')
print('PASS 822 labelled n=4 outcomes at P=8, covariance 82/1233; n=6 witness fixture only',flush=True)
q={}
with (R/'v5/Root/cov_n7.csv').open() as f:
 for row in csv.reader(f):
  n,p,t,i,j=map(int,row[:5]);q[p]=F(i,t),F(j,i) if i else None
need(q[13]==(F(5,6),F(4048,4815)) and q[14]==(F(2,3),F(121408885,182975158)),'seven-team conditional probabilities')
print('PASS n=7 fixture B draw probability, before -> after observing disjoint fixture A draw')
for p in (13,14): print(' P='+str(p),str(q[p][0]),'->',str(q[p][1]),flush=True)
c=sub('v5/Root/compare_cov.py')
need(len([x for x in c.splitlines() if 'independent match True' in x])==7,'n=4..10 marked tables')
print('PASS second stored representation: all 49 fixed-score strata for n=4..10, and all seven pooled rows',flush=True)
if arg.receipts:
 a=json.loads(sub('v5/Root/audit_n14.py'));b=json.loads(sub('v5/Root/audit_l41.py'))
 need(a['shards']==701 and a['reps']==45358111400,'L39 audit')
 need(b['status']=='PASS_four_prime_congruence_not_full_CRT' and b['complete_shards']==775 and b['complete_reps']==79155435870,'L41 audit')
 need(a['result']=='22252127440922723671484140835914794066918317347642809342617636913730129','n14 result')
 print('PASS L39: 701 stored shards / 17-prime reconstruction + 1 holdout; a(14)='+a['result'],flush=True)
 print('PASS L41: 775 stored shards / four corroborating residues, NOT a second full reconstruction',flush=True)
print('Limit: stored numbers, rational endpoints and a small exhaustive case checked; no production re-evaluation, general proof verification or human peer review.')
