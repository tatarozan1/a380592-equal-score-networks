"""Construct R0,R1,R2 exactly with formal Gaussian Wick moments.
We work with T=i*s and formal Gaussian Z=i*N(0,9/28); variance v=-9/28
is a Wick functional, never a probability law. No league counts are inputs."""
from fractions import Fraction as F
from collections import defaultdict
from functools import lru_cache
from math import comb, factorial, prod
import sympy as S
from sympy.polys.rings import ring
from sympy.polys.domains import QQ
import argparse
opt=argparse.ArgumentParser()
opt.add_argument('--depth',type=int,choices=(1,2,3),default=2,help='last power of 1/n; 1–3 are engineering guardrails')
depth=opt.parse_args().depth
ORDER=2*depth; JJ=ORDER+4; v=F(-9,28); alpha=F(20,81)
R,*gen=ring('T,'+','.join('W'+str(j) for j in range(1,JJ+1)),QQ)
T,*Wl=gen; W=[None]+Wl
rk=lambda x:R.from_dict({(0,)*(JJ+1):QQ.convert(x)})
r0=R.zero;one=R.one
def pplus(a,b):
 out=a.copy()
 for i,c in b.items():out[i]=out.get(i,0)+c
 return {i:c for i,c in out.items() if c}
def ptimes(a,b,cap,lo=-100):
 o={}
 for i,c in a.items():
  for j,d in b.items():
   if lo<=i+j<=cap:o[i+j]=o.get(i+j,0)+c*d
 return {i:c for i,c in o.items() if c}
def pscale(a,x):return {i:c*x for i,c in a.items() if c*x}
def ppow(a,n,cap):
 o={0:1}
 for j in range(n):o=ptimes(o,a,cap)
 return o
def pexp0(a,cap): # exp(a) with a(0)=0
 o={0:1}; cur={0:1}
 for j in range(1,cap+1):
  cur=ptimes(cur,a,cap);o=pplus(o,pscale(cur,F(1,factorial(j))))
 return o
def trunc(a,cap):return {i:c for i,c in a.items() if i<=cap and c}
def dfact(k):return prod(range(k,0,-2))
def E_monom(d):return dfact(d-1)*v**(d//2) if not d%2 else 0
capa=ORDER+7
a={1+2*j:F(comb(2*j,j),4**j*14**j) for j in range(capa//2+1)}
m=pplus({2:T},pscale(ptimes({1:1},a,capa),-W[1]))
def raw(l):
 vals={-2:rk(E_monom(l))}
 for j in range(1,l+1):
  if not (l-j)%2:vals[-1]=vals.get(-1,r0)+comb(l,j)*E_monom(l-j)*W[j]
 return vals
P=[{-2:one},{0:T}]
for j in range(2,JJ+1):
 o={}
 for l in range(j+1):
  term=ptimes(ppow(a,l,capa),ppow(m,j-l,capa),capa)
  o=pplus(o,pscale(ptimes(term,raw(l),capa),comb(j,l)))
 P.append(trunc(o,ORDER+2))
RR,A,B=ring('A,B',QQ)
cen=(3*A-F(4,3)*(A+B),-F(1,3)*(A+B),3*B-F(4,3)*(A+B))
mom=[RR.one]+[sum(z**h for z in cen)/3 for h in range(1,JJ+1)]
cum=[None]
for j in range(1,JJ+1):
 cum.append(mom[j]-sum(comb(j-1,r-1)*cum[r]*mom[j-r] for r in range(1,j)))
L={}
for j in range(3,JJ+1):
 out={}
 for (h,l),coef in cum[j].items():
  coef=F(int(coef.numerator),int(coef.denominator))
  term=pplus(ptimes(P[h],P[l],ORDER),pscale(P[h+l],-1))
  out=pplus(out,pscale(term,coef/F(factorial(j))))
 L=pplus(L,out)
assert L[0]==rk(F(-561,3136))+F(-13,84)*T+alpha*W[3] # i eta... -i beta s=-beta*T
# restore exact scalar relative to its limiting Gaussian: s²/9=-T²/9
L[2]-=T*T/9
Cpoly=pexp0({j:p for j,p in L.items() if j>0},ORDER)
# Univariate QQ polynomial moment for Wick with variance v
RR1,Z=ring('Z',QQ)
herm=[RR1.one,Z]
for d in range(2,JJ+1):herm.append(Z*herm[-1]-(d-1)*v*herm[-2])
def EW(p):
 return sum(F(int(c.numerator),int(c.denominator))*E_monom(a) for (a,),c in p.items())
@lru_cache(None)
def raw_tilt(tup,cap):
 p=RR1.one
 for i in tup:p*=herm[i]
 val={}
 for j in range(cap+1):
  co=EW(p)*alpha**j/factorial(j)
  if co:val[j]=co
  p*=herm[3]
 return val
# ratio at single observation to order 5; properly handles singleton negative prefactor
def pinv1(p,c):
 q={j:-a for j,a in p.items() if j>0}; res={0:1};cur={0:1}
 for j in range(1,c+1):cur=ptimes(cur,q,c);res=pplus(res,cur)
 return res
invphi=pinv1(raw_tilt((),ORDER+1),ORDER+1)
@lru_cache(None)
def biasedmoment(tup):return ptimes(raw_tilt(tup,ORDER+1),invphi,ORDER+1)
# standard multivariate cumulants recursively using partitions containing the first slot.
def subsets_tail(tup):
 n=len(tup)
 for mask in range(1<<(n-1)):
  a=tuple(x for j,x in enumerate(tup[1:]) if (mask>>j)&1)
  b=tuple(x for j,x in enumerate(tup[1:]) if not ((mask>>j)&1))
  yield (tup[0],)+a,b
@lru_cache(None)
def biasedcum(tup):
 a=biasedmoment(tup)
 for x,y in subsets_tail(tup):
  if y:a=pplus(a,pscale(ptimes(biasedcum(x),biasedmoment(y),ORDER+1),-1))
 return a
@lru_cache(None)
def Wcum(tup):
 return {j+len(tup)-2:c for j,c in biasedcum(tup).items() if 0<=j+len(tup)-2<=ORDER}
@lru_cache(None)
def Wmoment(tup):
 if not tup:return {0:F(1)}
 o={}
 for x,y in subsets_tail(tup):
  o=pplus(o,ptimes(Wcum(x),Wmoment(y),ORDER))
 return o
out=defaultdict(lambda:defaultdict(F))
for h,p in Cpoly.items():
 p=rk(p) if isinstance(p,(int,F)) else p
 for mon,coef in p.items():
  tj,*wj=mon;coef=F(int(coef.numerator),int(coef.denominator))
  tup=tuple(d for d,ex in enumerate(wj,1) for _ in range(ex))
  for k0,co in Wmoment(tup).items():
   if h+k0<=ORDER:out[h+k0][tj]+=coef*co
# characteristic factor exp(n log(phi) - limiting exponent) to order ORDER
phiM=raw_tilt((),ORDER+2); x0={j:v0 for j,v0 in phiM.items() if j}; lp={}
for j in range(1,ORDER+3): lp=pplus(lp,pscale(ppow(x0,j,ORDER+2),F((-1)**(j-1),j)))
cf=pexp0({j-2:c0 for j,c0 in lp.items() if j>2},ORDER)
result=defaultdict(lambda:defaultdict(F))
for h,dct in out.items():
 for j0,co in cf.items():
  if h+j0<=ORDER:
   for tj,val in dct.items():result[h+j0][tj]+=val*co
for h in range(ORDER+1):
 dd={tj:val for tj,val in sorted(result[h].items()) if val}
 print('eps^',h, 'T=i*s, ascending coefficients:', {j:str(a) for j,a in dd.items()})
 if h%2:assert not dd
 if h==2: assert dd=={0:F(47487961,361417728),1:F(17099,230496),2:F(-45,784),3:F(-1,81)}
if __name__=='__main__':
 import mpmath as m
 m.mp.dps=60;conv=lambda x:m.mpf(x.numerator)/x.denominator
 for r in (0,1,2):
  sums=[]
  for h in range(0,ORDER+1,2):
   sums.append(m.re(sum(m.exp(-m.mpf(12181)/65856-(2*m.pi*l)**2/9+2j*m.pi*l*(m.mpf(8)*(r-1)/3-m.mpf(13)/84))*sum(conv(a)*(2j*m.pi*l)**j for j,a in result[h].items()) for l in range(-23,24))))
  print('periodic coefficients, r='+str(r),[m.nstr(z,18) for z in sums])
