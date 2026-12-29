#!/usr/bin/env python3
"""Rational interval certification of signs in the conditional draw covariance.
Uses alternating exponential Taylor at x<=1/2 and outward integer scaling,
then positive tail geometric bounds. No floating-point result is a premise.
"""
from fractions import Fraction as F
from math import floor,ceil
B=10**70

def expneg(x):
    assert x>=0
    v=x;k=0
    while v>F(1,2):v/=2;k+=1
    s=term=F(1)
    for i in range(1,62):term*=-v/i;s+=term
    # last term is odd, alternating partial lower; add next term for upper
    lo=floor(B*s); hi=ceil(B*(s-term*v/62))
    for _ in range(k):lo=lo*lo//B;hi=(hi*hi+B-1)//B
    return F(lo,B),F(hi,B)

def mul(iv,jv):
    z=[a*b for a in iv for b in jv];return min(z),max(z)
def add(iv,jv):return iv[0]+jv[0],iv[1]+jv[1]
def div(iv,jv):
    assert jv[0]>0
    return mul(iv,(1/jv[1],1/jv[0]))
def txt(iv,places=15):
    b=10**places
    def st(v):return ('-' if v<0 else '')+str(abs(v)//b)+'.'+str(abs(v)%b).zfill(places)
    return f'[{st(floor(iv[0]*b))}, {st(ceil(iv[1]*b))}]'

def main():
    for r in range(3):
        eta=F(8*(r-1),3);beta=F(13,84);mode=floor(eta-beta+F(1,2));x0=F(mode)-eta;N=12
        def weight(j):return expneg(F(9,4)*((x0+j+beta)**2-(x0+beta)**2))
        moments=[]
        for power in (0,1,2):
            v=(F(0),F(0))
            for j in range(-N,N+1):v=add(v,mul(weight(j),((x0+j)**power,)*2))
            tails=F(0)
            for sign in (-1,1):
                first=sign*(N+1);x=abs(x0+first)
                # Every step farther from mode increases squared distance by at least 2N.
                # The polynomial factor ratio is <=4; exp(-9N/2)<1/8, so <=1/2.
                assert expneg(F(9*N,2))[1]<F(1,8) and x>1
                tails+=2*weight(first)[1]*x**power
            moments.append((v[0]-(tails if power%2 else 0),v[1]+tails))
        mean=div(moments[1],moments[0]);second=div(moments[2],moments[0]);sq=mul(mean,mean)
        var=second[0]-sq[1],second[1]-sq[0]; target=F(13,63);sign=var[0]-target,var[1]-target
        assert sign[1]<0 if r in (0,1) else sign[0]>0
        print(r,'mean',txt(mean),'variance',txt(var),'disjoint-scaled coefficient',txt(sign),'sign','NEG' if r<2 else 'POS')
if __name__=='__main__':main()
