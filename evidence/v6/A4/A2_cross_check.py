"""Exhaustive, standalone A2 switch witness audit at n=4,5, plus a nonvacuous regular witness at n=6.
Input generator uses literal labelled outcomes, no A2 production code.
A2 arcs point from winner to loser, while generator's arcs point oppositely.
"""
from itertools import combinations
from collections import Counter,defaultdict
from fractions import Fraction as Q
import sys
from exhaustive_schedule_generator import schedules
def slot(e):u,v,s=e;return min(u,v),max(u,v),s
def pair(e):return slot(e)[:2]
def edges(n,T):
    w=[0]*n;l=[0]*n;N=[set() for i in w];P=defaultdict(list);O=[[] for i in w];I=[[] for i in w]
    for e in T:
        u,v,s=e;w[u]+=1;l[v]+=1;N[u].add(v);N[v].add(u);P[pair(e)].append(e);O[u].append(e);I[v].append(e)
    return w,l,N,P,O,I
def move(e,a,b):
    u,v,s=e;assert (u==a)^(v==a);return b if u==a else u,b if v==a else v,s
def valid(n,S):
    assert len(S)==2*n and len({slot(e) for e in S})==2*n
    w,l,N,P,O,I=edges(n,S)
    assert all(2*w[i]-l[i]==2 for i in range(n)) and all(u!=v for u,v,s in S)
    return w,l
def inspect(n,S,exact_inverse=True):
    w,l,N,P,O,I=edges(n,S);D=[w[i]+l[i] for i in range(n)]
    V=sum((x-2)**2 for x in w);regular=[i for i in range(n) if w[i]==2];A=len(regular);N1=w.count(1);N3=w.count(3)
    assert sum(D)==4*n and sum(d*d for d in D)==16*n+9*V and N1>=N3
    assert 4*V>=0 and 4*(A*A)-9*(n-A)**2 >= (13*A-9*n)*n
    rf=ri=df=di=0;forbidden_min=None
    for a in regular:
        B=[b for b in regular if b!=a and b not in N[a] and not N[a]&N[b]]
        assert len(B)>=A-1-D[a]-sum(D[i] for i in N[a])
        for b in B:
            for win in O[a]:
                rem={win,*I[a]};add={move(e,a,b) for e in rem};T=(S-rem)|add
                ww,ll=valid(n,T);assert (ww[a],ll[a],ww[b],ll[b])==(1,0,3,4)
                assert (T-add)|{move(e,b,a) for e in add}==S
                rf+=1
    assert rf>=2*(A*A-5*A-sum(d*d for d in D))
    if exact_inverse:
        sp={slot(e) for e in S}
        for a in range(n):
            if w[a]!=1:continue
            for b in range(n):
                if w[b]!=3:continue
                for win in O[b]:
                    if a in win[:2]:continue
                    for losses in combinations(I[b],2):
                        if any(a in e[:2] for e in losses):continue
                        rem={win,*losses};new={move(e,b,a) for e in rem}
                        if len(new)!=3 or any(slot(e) in sp for e in new):continue
                        T=(S-rem)|new
                        ww,ll,NN,*_=edges(n,T)
                        if b in NN[a] or NN[a]&NN[b]:continue
                        assert ww[a]==ww[b]==2
                        assert (T-new)|{move(e,a,b) for e in new}==S
                        ri+=1
        assert ri<=18*N1*N3
    low=[x<=3 for x in w]
    assert sum(D[i] for i in range(n) if not low[i])*3<=5*V
    high=sum(len(E)==2 and not(low[u] and low[v]) for (u,v),E in P.items())
    lowpairs=[E for (u,v),E in P.items() if len(E)==2 and low[u] and low[v]]
    B=len(lowpairs)+high;assert 6*high<=5*V and B<=n
    L=[e for e in S if low[e[0]] and low[e[1]]];assert 3*len(L)>=6*n-5*V
    sr=0
    for e in L:
        u,v,s=e
        sr+=w[u]*l[v]+w[v]*l[u]
        assert w[u]*l[v]+w[v]*l[u]<=2*w[u]*(w[u]-1)+2*w[v]*(w[v]-1)
    assert sr<=16*A+84*N3<=16*n+26*V
    for E in lowpairs:
        for e in E:
            u,v,s=e;surv=next(f for f in E if f!=e)
            F=[f for f in L if f[1] not in N[u] and f[0] not in N[v] and f[0]!=v and f[1]!=u]
            assert len(L)-len(F)<=49
            for f in F:
                a,b,t=f;assert len({u,v,a,b})==4
                x=(u,b,s);y=(a,v,t)
                assert pair(x) not in P and pair(y) not in P
                T=(S-{e,f})|{x,y};ww,ll=valid(n,T);assert ww==w and ll==l and surv in T
                assert (T-{x,y})|{(u,v,s),(a,b,t)}==S
                df+=1
    assert 3*df>=2*len(lowpairs)*(6*n-5*V-147)
    if exact_inverse:
        sp={slot(e) for e in S}
        for s0 in L:
            a0,b0,j=s0
            for u,v in ((a0,b0),(b0,a0)):
                for x in O[u]:
                    _,b,s=x
                    if s==j or len(P[pair(x)])!=1:continue
                    for y in I[v]:
                        a,_,t=y
                        if len({u,v,a,b})!=4 or not(low[a] and low[b]) or len(P[pair(y)])!=1:continue
                        e=(u,v,s);f=(a,b,t)
                        if slot(e) in sp or slot(f) in sp:continue
                        T=(S-{x,y})|{e,f};ww,ll,NN,PP,*_=edges(n,T)
                        assert ww==w and ll==l and len(PP[pair(e)])==2
                        assert b not in NN[u] and a not in NN[v] and a!=v and b!=u
                        assert (T-{e,f})|{x,y}==S
                        di+=1
        assert di<=sr
    return V,B,rf,ri,df,di
for n in map(int,sys.argv[1:] or (4,5)):
    C=Counter();classes=defaultdict(lambda:[0,0,0]);A=0
    I=If=J=0;e0=(0,1,1);f0=(2,3,1)
    for draw in schedules(n):
        S=frozenset((v,u,k) for u,v,k in draw)
        V,B,rf,ri,df,di=inspect(n,S)
        A+=1;C.update(V=V,B=B,regular_forward=rf,regular_inverse=ri,double_forward=df,double_inverse=di)
        k=classes[V];k[0]+=df;k[1]+=di;k[2]+=1
        p={slot(e) for e in S};I+=e0 in p;If+=f0 in p;J+=e0 in p and f0 in p
    assert A=={4:822,5:97304}[n]
    assert C['regular_forward']==C['regular_inverse'] and C['double_forward']==C['double_inverse']
    assert all(df==di for df,di,cnt in classes.values())
    p=Q(2,n-1);assert Q(I,A)==Q(If,A)==p
    v=Q(C['V'],A*n);cov=Q(J,A)-p*p
    assert (n-1)*(n-2)*(n-3)*cov==2-Q(8,n-1)+Q(2*C['B'],A*n)-9*v
    print('n',n,'all schedules',A,'V-classes',len(classes),'witnesses',dict(C),'cov',cov,'EXHAUSTIVE PASS',flush=True)
# Regular switches are geometrically impossible at n<=5. A disjoint union of doubled 3-cycles gives a nonzero test at n=6.
S=frozenset((i,c+(i-c+1)%3,k) for c in (0,3) for i in range(c,c+3) for k in (1,2))
V,B,rf,ri,df,di=inspect(6,S)
assert rf>0 and V==0
print('n6 disjoint doubled cycles: regular forward/inverse descriptors verified',rf)
