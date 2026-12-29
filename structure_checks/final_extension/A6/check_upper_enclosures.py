#!/usr/bin/env python3
"""Independent rational upper-score s=2 certificate: coarser total exponential tail.
No import from A2's checker. Tests only limiting constants, not finite-n graph law.
"""
from fractions import Fraction as F
from math import factorial
def bounds(r,z):
    assert 0<=z<=5 and r in (0,1,2)
    p=sum((z**h/F(factorial(h)) for h in range(r,46,3)),F(0))
    # All omitted terms have h>=46, so bound by the entire exponential tail.
    # After the h=46 term every term has ratio <=5/47<1/2.
    return p,p+2*z**46/F(factorial(46))
def sign_interval(r,z):
    fp=bounds((r-1)%3,z); f=bounds(r,z)
    return z*fp[0]-4*f[1],z*fp[1]-4*f[0]
la,lb=F('4.02166736175'),F('4.02166736177')
assert sign_interval(1,la)[1]<0<sign_interval(1,lb)[0]
fmin=bounds(1,la)[0];fmax=bounds(1,lb)[1]
def excess_sign(x):
    return la*bounds(0,la*x)[0]-4*x*fmax,lb*bounds(0,lb*x)[1]-4*x*fmin
xa,xb=F('0.05410618449'),F('0.05410618452')
assert excess_sign(xa)[0]>0>excess_sign(xb)[1]
glo=bounds(1,la*xa)[0]/fmax
ghi=bounds(1,lb*xb)[1]/fmin
ell,upp=1-ghi,1-glo
p1lo,p1hi=la/fmax,lb/fmin
for name,lo,hi,a,b in [
   ('giant fraction',ell,upp,'0.9883051395','0.9883051397'),
   ('same component probability',ell**2,upp**2,'0.9767470487','0.9767470491'),
   ('isolated pair count per vertex',p1lo**2/8,p1hi**2/8,'0.0058349006','0.0058349008')
]:
    assert 0<F(a)<=lo<=hi<=F(b)<1
    print(f'PASS {name}: [{a}, {b}]')
print('PASS saddle and interior branch-point brackets with independent full-exponential tail through degree 45.')
