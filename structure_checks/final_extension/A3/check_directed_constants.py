#!/usr/bin/env python3
"""Rational enclosures for two tilted record laws and the odd-R source-cycle mean."""
from fractions import Fraction as Q
from decimal import Decimal,localcontext

def enclose(r,t,J=40):
    x0=(r+1)//2
    u=Q(1); M=[u,u*(x0-r),u*(x0-r)**2]
    def ratio(x):return t/((x+1)*(2*x-r+1)*(2*x-r+2))
    for x in range(x0,J):
        u*=ratio(x)
        d=x+1-r
        for i in range(3):M[i]+=u*d**i
    z=ratio(J);a=J-r
    assert 0<z<1 and a>0
    h0=z/(1-z);h1=z/(1-z)**2;h2=z*(1+z)/(1-z)**3
    H=[u*h0,u*(a*h0+h1),u*(a*a*h0+2*a*h1+h2)]
    return M,[x+y for x,y in zip(M,H)]
def tilt(r,tlo,thi):
    l,lu=enclose(r,tlo);h,hu=enclose(r,thi)
    assert lu[1]<0<h[1]   # monotone mean, exact sign at bracket
    return Q(1,hu[0]),Q(1,l[0]), l[2]/hu[0],hu[2]/l[0]
def interval(lo,hi,digits=10):
    f=10**digits
    L=(lo*f).numerator//(lo*f).denominator
    U=-((-hi*f).numerator//(-hi*f).denominator)
    return '[%d.%0*d, %d.%0*d]'%(L//f,digits,L%f,U//f,digits,U%f)
tlo=Q(10981530,10**6);thi=Q(10981531,10**6)
p0,p1,v0,v1=tilt(2,tlo,thi)
# For R=2, the weight ratio x=1 to x=2 is tau/4.
theta0=p0*tlo/4;theta1=p1*thi/4
print('R2 pi(1) lossless interval',interval(p0,p1))
print('R2 pi(2) exponential base interval',interval(theta0,theta1))
print('R2 v interval',interval(v0,v1))
assert Q(2144,10000)<p0<p1<Q(2146,10000)
assert Q(5887,10000)<theta0<theta1<Q(5890,10000)
qlo,qhi,_,_=tilt(3,Q(32676997,10**6),Q(32676998,10**6))
qlo*=Q(2,3);qhi*=Q(2,3)
def mu(q,k,J=24):
    z=(1-Q(1,k))*q*q/2+sum(q**j/j for j in range(3,J+1))
    return z,z+q**(J+1)/((J+1)*(1-q))
l=mu(qlo,2)[0];u=mu(qhi,2)[1]
assert 0<l<u<1
# For 0<x<1 the alternating expansion brackets 1-exp(-x) and is increasing.
pmin=l-l*l/2+l**3/6-l**4/24
pmax=u-u*u/2+u**3/6
print('R3 q interval',interval(qlo,qhi))
print('R3 k2 mean source cycle count interval',interval(l,u))
print('R3 k2 probability at least one source cycle (%) interval',interval(100*pmin,100*pmax))
assert Q(104,10000)<pmin<pmax<Q(105,10000)
print('PASS exact rational bracketing; numerical estimates are limits, not finite-n errors.')
