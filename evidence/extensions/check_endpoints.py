"""Exact rational/integer endpoint checks for the three finite thresholds."""
from fractions import Fraction as F
def need(ok,msg):
 if not ok: raise ValueError(msg)
def s(n): return F(4*n-84,13*n+36)
# The following positive determinant is the numerator of s'(n).
need(4*36+13*84>0,'monotonic dispersion bound')
need(s(948)==F(3,10) and 2048>=948,'dispersion endpoint')
# H=64*k. The symbolic coefficients in kH/(4*2048*k*k)
# cancel; (k-1)/(2*H) <= k/(128*k) for positive k.
need(F(64,4*2048)==F(1,128),'first bracket bound')
need(F(1,2*64)==F(1,128),'second bracket bound')
beta=F(1,128)+F(1,128)
a=F(2)+32*beta
b=-9+18*beta
need((a,b)==(F(5,2),-F(279,32)),'combining bounds')
margin=a+b*F(3,10)
need(margin==-F(37,320),'uniform negative margin')
print('2048 k^2: Q <=',margin,'PASS')
# k=1: verify polynomial coefficients by ordinary integer multiplication.
def mul(x,y):
 z=[0]*(len(x)+len(y)-1)
 for i,a in enumerate(x):
  for j,b in enumerate(y):z[i+j]+=a*b
 return z
left=mul([-1,1],[36,13]);right=mul([-84,4],[-1,1])
coeff=[2*x-9*y for x,y in zip(left,right)]
coeff[0]-=8*36;coeff[1]-=8*13
need(coeff==[-1116,734,-10],'k=1 numerator identity')
v=10*72**2-734*72+1116
need(v==108 and 20*72-724>0 and 20>0,'positive numerator and increasing difference')
u=-F(v,(72-1)*(13*72+36))
need(u<0 and u==2-F(8,71)-9*s(72),'k=1 strict endpoint')
print('k=1 n=72: exact Q upper at endpoint',u,'PASS')
# Independently reproduce the n=500 rational comparisons from V6.
n=500
v0=F(8*n,2*n-49);v1=-F(n,6)+F(21*n,F(n,3)-49)
need(v0<6 and v1<6 and F(n,3)-49>0,'double-round convex endpoint bounds')
need((v0,v1)==(F(4000,951),F(6250,1059)),'double-round exact endpoints')
margin=7*s(n)-F(12,n)-2
need(margin==F(5723,204250) and margin>0,'double-round strict margin')
print('k=2 n=500: Q <',-margin,'PASS')
