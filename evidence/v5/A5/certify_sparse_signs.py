#!/usr/bin/env python3
"""Rational brackets for C_R=R-9Var(W), polynomial-weighted factorial tails.
Uses Python standard library only. Optional: --marked path/to/A3 for finite checks.
All lines marked CERT use fractions.Fraction; floats are used only to propose
bracketing tau candidates, never to certify them. Run from any working dir.
"""
from fractions import Fraction as Q
from pathlib import Path
import argparse, csv
from check_lower_edge import cycles

def find_tau(R):
    x0=(R+1)//2
    def sign(t):
        q=1.; s=float(x0-R)
        for x in range(x0,4*R+80):
            q*=t/((x+1)*(2*x-R+1)*(2*x-R+2))
            s+=(x+1-R)*q
        return s>0
    h=R**3*4
    while not sign(h): h*=2
    l=0
    for _ in range(60):
        m=(h+l)/2
        if sign(m): h=m
        else: l=m
    return int((h+l)/2*10**7)

def moment_enclosures(R,t,J):
    # Base mass 1 at minimal allowed x. Positive ratios q_x strictly decrease.
    x0=(R+1)//2; u=Q(1); M=[Q(1), Q(x0-R),Q((x0-R)**2)]
    def ratio(x): return t/((x+1)*(2*x-R+1)*(2*x-R+2))
    for x in range(x0,J):
        u*=ratio(x); j=x+1-R
        for i in range(3): M[i]+=u*j**i
    q=ratio(J); a=J-R; assert a>=0 and 0<q<1
    h0=q/(1-q); h1=q/(1-q)**2; h2=q*(1+q)/(1-q)**3
    H=[u*h0,u*(a*h0+h1),u*(a*a*h0+2*a*h1+h2)]
    return list(zip(M,[m+h for m,h in zip(M,H)]))

def cert(R):
    k=find_tau(R); scale=10**7; J=2*R+36
    for width in (1,5,30):
        tl,th=Q(k-width,scale),Q(k+1+width,scale)
        a,b=moment_enclosures(R,tl,J),moment_enclosures(R,th,J)
        if a[1][1]<0<b[1][0]: break
    else: raise AssertionError(('no bracket',R))
    # At tau E(X-R)=0. For j=0,2, every coefficient in M_j is nonnegative:
    # partial sum at tl <= M_j(tau) <= upper tail bound at th.
    v0,v1=a[2][0]/b[0][1],b[2][1]/a[0][0]
    return (tl,th,J,v0,v1,R-9*v1,R-9*v0)

def outward(x,y, digits=6):
    scale=10**digits; a=x*scale; b=y*scale
    def s(i):
        x,y=divmod(abs(i),scale)
        return ('-' if i<0 else '')+str(x)+'.'+str(y).zfill(digits)
    return '['+s(a.numerator//a.denominator)+','+s(-((-b.numerator)//b.denominator))+']'

def main():
    p=argparse.ArgumentParser(); p.add_argument('--max-r',type=int,default=24)
    p.add_argument('--marked',type=Path,default=None)
    arg=p.parse_args(); print('R tau_lower tau_upper truncation variance_interval coefficient_interval')
    for R in range(2,arg.max_r+1):
        a,b,J,l,u,cl,cu=cert(R); assert cu<0
        print('CERT',R,str(a),str(b),J,outward(l,u),outward(cl,cu))
    if arg.marked:
        for f in sorted(arg.marked.glob('n[0-9]*.csv')):
            if not f.stem[1:].isdigit(): continue
            rows=list(csv.DictReader(f.open()))
            if not rows or 'ordered_disjoint_decisive_incidence' not in rows[0]:continue
            n=int(f.stem[1:])
            if n<4:continue
            row=next((r for r in rows if int(r['P'])==2*(n-1)+1),None)
            if not row:continue
            A=cycles(n,2); assert A==int(row['A'])
            p=Q(1,n-1); j=Q(2*cycles(n-2,2),A)
            our=(p-2*p*p+j)/((n-2)*(n-3))
            marker=Q(int(row['ordered_disjoint_decisive_incidence']),A*n*(n-1)*(n-2)*(n-3))-p*p
            assert our==marker and our>0
            print('EXACT R=1 finite disjoint covariance, marker agreement:',n,our)
    print('ALL CERTIFICATES PASS')
if __name__=='__main__': main()
