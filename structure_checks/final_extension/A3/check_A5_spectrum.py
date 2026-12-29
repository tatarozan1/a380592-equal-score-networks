#!/usr/bin/env python3
"""Independent literal-outcome and exact integer-matrix validation of the A5 spectrum."""
from itertools import combinations, permutations, product
from fractions import Fraction as F
from math import comb
from collections import Counter,defaultdict
class Acc:
    def __init__(self,n,k,w,d):
        self.n=n;self.k=k;self.w=w;self.d=d
        self.games=[(i,j) for i,j in combinations(range(n),2) for _ in range(k)]
        self.D=3*len(self.games);self.N=0
        self.marg=[0]*self.D
        self.J=[[0]*self.D for _ in range(self.D)]
        self.extra=[0]*8
    def add(self,out):
        n,k=self.n,self.k
        self.N+=1; ids=[3*i+x for i,x in enumerate(out)]
        for a in ids:
            self.marg[a]+=1
            for b in ids:self.J[a][b]+=1
        h=sum(x==0 for (i,j),x in zip(self.games,out) if i==0 or j==0)
        T=out.count(0); x=out[:k].count(0); y=out[:k].count(1)-out[:k].count(2)
        v=(h,h*h,T,T*T,x,x*x,y,y*y)
        for i,vv in enumerate(v):self.extra[i]+=vv
    def check(self,P=None):
        n,k,w,d,N=self.n,self.k,self.w,self.d,self.N
        M=comb(n,2);assert N
        Eh,h2,Et,T2,Ex,x2,Ey,y2=map(lambda z:F(z,N),self.extra)
        vx=x2-Ex*Ex;vy=y2-Ey*Ey;t=T2-Et*Et;U=h2-Eh*Eh-4*t/n**2
        assert Ey==0
        q=Et/(k*M);a2=F((w-2*d)**2*(n-2),w*w*n)
        rho0=t/M;rho1=n*U/((n-1)*(n-2));rho2=(M*vx-rho0-(n-1)*rho1)/(M-n)
        eta1=a2*rho1;eta2=(M*vy-(n-1)*eta1)/(M-n+1)
        j0=next(i for i,p in enumerate(self.games) if p==(0,2))
        direct=F(self.J[0][3*j0+1]-self.J[0][3*j0+2],N)
        pred=F(w-2*d,w)*U/(k*k*(n-1)*(n-2));assert direct==pred
        if P is not None and w!=2*d:assert t==0
        # Scale covariance by N^2 to an exact integer matrix.
        K=[[N*self.J[i][j]-self.marg[i]*self.marg[j] for j in range(self.D)] for i in range(self.D)]
        e=Counter()
        for val,mult in [(0,k*M+n-1),(3*rho0/(2*k),1),(3*rho2/(2*k),M-n),
                         (eta2/(2*k),M-n+1),((3+a2)*rho1/(2*k),n-1)]:
            e[F(val)*N*N]+=mult
        if k>1:
            lx=(k*k*q*(1-q)-vx)/(k*(k-1));ly=(k*k*(1-q)-vy)/(k*(k-1))
            e[3*lx*N*N/2]+=(k-1)*M;e[ly*N*N/2]+=(k-1)*M
        assert all(x.denominator==1 and x>=0 for x in e) and sum(e.values())==self.D
        e={int(x):v for x,v in e.items() if v}
        I=[[int(i==j) for j in range(self.D)] for i in range(self.D)]
        def mul(A,B):
            return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]
        # Integer annihilating polynomial and traces through degree r-1 prove
        # the exact spectrum because the covariance matrix is real symmetric.
        R=I
        for v in e:
            L=[[x-int(i==j)*v for j,x in enumerate(row)] for i,row in enumerate(K)]
            R=mul(R,L)
        assert all(x==0 for row in R for x in row)
        R=I
        for m in range(len(e)):
            assert sum(R[i][i] for i in range(self.D))==sum(v**m*r for v,r in e.items())
            R=mul(R,K)
        print('n',n,'k',k,'scoring',(w,d,0),'P',P,'N',N,'cross',direct,'spectrum PASS')
        if w==2*d and k==1 and q<1:
            net=F(self.J[1][3*j0+1]-self.J[1][3*j0+2],self.marg[1])
            assert net==-F(1,n-2)
            print('balanced conditional net',net,'PASS')
def run(n,k,w,d):
    mix=Acc(n,k,w,d);by={}
    games=mix.games
    for tape in product((0,1,2),repeat=len(games)):
        score=[0]*n
        for (i,j),x in zip(games,tape):
            if x==0:score[i]+=d;score[j]+=d
            elif x==1:score[i]+=w
            else:score[j]+=w
        if len(set(score))>1:continue
        mix.add(tape)
        P=score[0]
        if P not in by:by[P]=Acc(n,k,w,d)
        by[P].add(tape)
    mix.check()
    for P,s in sorted(by.items()):s.check(P)
run(4,1,2,1)
run(4,2,3,1)
# Independently construct the nonzero legal n=5 orbit in A5's proof.
games=Counter()
arcs=[(0,1),(1,2),(2,1),(1,3),(3,1),(1,4),(4,1),(2,3),(3,4),(4,2)]
for i,j in arcs:games[i,j]+=1
out=Counter(i for i,j in arcs);inc=Counter(j for i,j in arcs)
assert all(2*out[i]-inc[i]==2 for i in range(5))
s=F(0);g2=F(0)
for perm in permutations(range(5)):
    a,b,c,*_=perm
    x=F(2-games[a,b]-games[b,a],2)
    y=F(games[a,c]-games[c,a],2)
    s+=x*y
    h=8-out[a]-inc[a]
    g2+=(h-4)**2
assert s/120==F(1,40) and g2/120==F(18,5)
assert F(1,3)*(g2/120)/(4*4*3)==s/120
print('n5 constructed legal orbit: nonzero cross compensation 1/40, conditional net 1/20 PASS')
