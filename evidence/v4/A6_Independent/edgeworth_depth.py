"""Independent exact signed corrections to any implemented depth 0..3, in the variance -9/28 Gaussian Wick algebra; z=i*s.
Computes through epsilon^(2*depth) using cumulants of tilted iid sums, not phase-space data."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
from sys import argv
ORDER=int(argv[1]) if len(argv)>1 else 3
assert 0<=ORDER<=3
D=2*ORDER
TAIL=D+2
DEG=D+4
from math import comb,factorial
from functools import lru_cache
from sympy.polys.rings import ring
from sympy import QQ
from collections import defaultdict
R,*gens=ring(",".join([f"w{i}" for i in range(1,DEG+1)]+["z"]),QQ)
W=[R.one]+gens[:-1];z=gens[-1]; var=F(-9,28); gam=F(20,81)
def rat(x):
 return F(int(x.numerator),int(x.denominator))
def qq(x):
 x=F(x);return QQ(x.numerator,x.denominator)
def add1(A,j,u):
 A[j]=A.get(j,0)+u
def mul(A,B,k):
 C={}
 for i,u in A.items():
  for j,v in B.items():
   if i+j<=k:add1(C,i+j,u*v)
 return C
def pw(A,n,k):
 C={0:R.one}
 for _ in range(n):C=mul(C,A,k)
 return C
@lru_cache(None)
def sig(r):
 P={}
 # i*t_i = eps*A*Y_i + eps^2(z - A*W1), Y_i=i(3/sqrt(28))*Z_i, A=(1-eps²/14)^(-1/2)
 A={2*k:qq(F(comb(2*k,k),56**k))*R.one for k in range(1+TAIL//2+2)}
 B={k:-x*W[1] for k,x in A.items()};B[0]+=z
 for h in range(r+1):
  j=r-h;off=r+h-2
  if off>TAIL:continue
  single={}
  for t in range(j//2+1):
   deg=j-2*t
   raw=F(factorial(j),factorial(deg)*2**t*factorial(t))*var**t
   add1(single,int(deg>0),qq(raw)*W[deg])
  V=mul(mul(pw(A,j,TAIL-off),pw(B,h,TAIL-off),TAIL-off),single,TAIL-off)
  for k,x in V.items():add1(P,k+off,comb(r,h)*x)
 return P
G,X,Y=ring("U,V",QQ)
mu=[G.one];ka=[G.zero]
# Centered per-fixture scores, evaluated on the phases after multiplication by i.
exc=[(5*X-4*Y)/3,-(X+Y)/3,(5*Y-4*X)/3]
for j in range(1,DEG+1):
 mu.append(sum(u**j for u in exc)/3)
 ka.append(mu[j]-sum(comb(j-1,q-1)*ka[q]*mu[j-q] for q in range(1,j)))
A={}
for j in range(3,DEG+1):
 for (h,k),v in ka[j].items():
  m=mul(sig(h),sig(k),D)
  for d,b in sig(j).items():
   if d<=D:add1(m,d,-b)
  for d,b in m.items():add1(A,d,b*(v/QQ(factorial(j))))
assert not any(val for k,val in A.items() if k<0)
assert A[0]==qq(F(-561,3136))*R.one-qq(F(13,84))*z+qq(gam)*W[3],A[0]
if D>=2:A[2]-=z**2/9 # scalar Gaussian correction: +s^2/9 = -z^2/9.
E={0:R.one}
for h in range(1,D+1):E[h]=sum(i*A[i]*E[h-i] for i in range(1,h+1))/h
# H_a H_b = sum_j bin(a,j)bin(b,j)j! v^j H_(a+b-2j), v=-9/28.
@lru_cache(None)
def hermprod_mean(slots):
 if len(slots)==0:return F(1)
 if len(slots)==1:return F(int(slots[0]==0))
 a,b,*rest=slots
 return sum(F(comb(a,j)*comb(b,j)*factorial(j))*var**j*hermprod_mean(tuple(sorted((*rest,a+b-2*j)))) for j in range(min(a,b)+1))
def raw(B,h):return gam**h*hermprod_mean(tuple(sorted(B+(3,)*h)))/factorial(h)
phi=[raw((),h) for h in range(D+3)]
@lru_cache(None)
def single(B,k):
 # Moments under individual exponential tilt, divided by phi.
 return raw(B,k)-sum(phi[h]*single(B,k-h) for h in range(1,k+1))

@lru_cache(None)
def slices(t):
 # Distinct subsets containing the first item, with their multiplicities among labelled slots.
 c=Counter(t[1:]); items=tuple(sorted(c.items()));out=[]
 for v in product(*(range(k+1) for _,k in items)):
  a=[t[0]];b=[];m=1
  for (j,k),r in zip(items,v):
   a.extend([j]*r);b.extend([j]*(k-r));m*=comb(k,r)
  out.append((tuple(sorted(a)),tuple(b),m))
 return out
@lru_cache(None)
def cum(B,h):
 # Coefficient of epsilon^h in the cumulant of one tilted observation.
 o=single(B,h)
 for a,b,m in slices(B):
  if b:o-=m*sum(cum(a,j)*single(b,h-j) for j in range(h+1))
 return o
@lru_cache(None)
def tilted(t,h):
 # W-variable cumulant for a block of size v is epsilon^(v-2)*single-observation cumulant.
 # Reconstruct normalized moments by cumulant partition recurrence, restricting advance to h.
 if not t:return F(int(h==0))
 o=F(0)
 for a,b,m in slices(t):
  lo=max(0,len(a)-2)
  if lo>h:continue
  for j in range(lo,h+1):
   z=cum(a,j+2-len(a))
   if z:o+=m*z*tilted(b,h-j)
 return o
# phi^(eps^-2)/exp(phi[2]); use phi'/phi to get log coefficients.
logp=[F(0)]
for k in range(1,D+3):
 logp.append(phi[k]-sum((j*logp[j]*phi[k-j] for j in range(1,k)),F(0))/k)
f=[F(1)]
for h in range(1,D+1):f.append(sum(j*logp[j+2]*f[h-j] for j in range(1,h+1))/h)
zout=[defaultdict(F) for _ in range(D+1)]
for d in range(D+1):
 for es,c in E[d].items():
  t=tuple(j for j,b in enumerate(es[:-1],1) for _ in range(b));v=rat(c)
  for h in range(D+1-d):
   zout[d+h][es[-1]]+=v*sum(f[j]*tilted(t,h-j) for j in range(h+1))
for h,vals in enumerate(zout):
 print('eps^%d polynomial in z=i*s:'%h,{k:str(v) for k,v in sorted(vals.items()) if v})
assert all(not any(zout[j].values()) for j in range(1,D+1,2))
if D>=2:assert {k:v for k,v in zout[2].items() if v}=={0:F(47487961,361417728),1:F(17099,230496),2:F(-45,784),3:F(-1,81)}
