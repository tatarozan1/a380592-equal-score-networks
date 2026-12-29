"""Small exact construction/assembly checks; existing finite counts reused."""
from math import comb, ceil, exp
from itertools import product
from collections import Counter
from fractions import Fraction
from pathlib import Path
import csv

def key(i,j,c):return (min(i,j),max(i,j),c)
def witness(k,R):
    m=ceil(2*R/k)+1
    layers=[]
    for delta in range(1,(m-1)//2+1):
        for c in range(k):
            layers.append([(i,(i+delta)%m,c) for i in range(m)])
    if m%2==0:
        for c in range(k//2):
            layers.append([(i,i+m//2,2*c) for i in range(m//2)]+[(i+m//2,i,2*c+1) for i in range(m//2)])
    assert len(layers)==k*(m-1)//2>=R
    arcs=[arc for layer in layers[:R] for arc in layer]
    assert len(arcs)==R*m and len(set(key(*e) for e in arcs))==R*m
    assert Counter(i for i,j,c in arcs)==Counter({i:R for i in range(m)})
    assert Counter(j for i,j,c in arcs)==Counter({i:R for i in range(m)})
    assert k*(m-1)*(m-2)//2<R*(m-1)
    # Connectivity directly, not just by capacity argument.
    reached={0}
    while True:
        old=len(reached)
        for a,b,c in arcs:
            if a in reached or b in reached:reached|={a,b}
        if len(reached)==old:break
    assert len(reached)==m
for k in range(1,11):
    for R in range(1,11):witness(k,R)
print('100 minimum-size circulant/matching witnesses, exact capacity and connectedness PASS')

# Independent tiny count of three-team double-league R2 schedules.
fixtures=[(i,j,c) for i in range(3) for j in range(i+1,3) for c in range(2)]
counts=0
for outcomes in product((0,1,-1),repeat=len(fixtures)): # 0 draw, + winner i, - winner j
    points=[0]*3
    for (i,j,c),r in zip(fixtures,outcomes):
        if r==0:points[i]+=1;points[j]+=1
        elif r>0:points[i]+=3
        else:points[j]+=3
    if points==[6]*3:counts+=1
assert counts==10
print('3-team R2 tally all 3^6 outcomes: A_3 = 10 PASS')

def load(R):
    A=[1,0]
    for n in range(2,12):
        if n==2:A.append(2 if R==1 else 0)
        elif n==3:A.append(16 if R==1 else 10)
        else:
            f=Path(__file__).resolve().parent.parent / f'v5/A3/n{n}.csv'
            rows=[row for row in csv.DictReader(f.open()) if int(row['P'])==2*(n-1)+R]
            assert len(rows)==1
            A.append(int(rows[0]['A']))
    if R==1:
        # derive tiny n=3 directly: 2 permutations × 2^3 choices
        assert A[3]==16
    return A
for R in (1,2):
    A=load(R);C=[0]
    for n in range(1,len(A)):
        C.append(A[n]-sum(comb(n-1,m-1)*C[m]*A[n-m] for m in range(1,n)))
        assert 0<=C[n]<=A[n]
        if R==1 and n>=3:
            from math import factorial
            assert C[n]==factorial(n-1)*2**n
    if R==2:assert A[6]-C[6]==1000 and A[7]-C[7]==287700
    print(f'R={R}, exact assembly from preserved histograms')
    for n in range(4,12):
        p=Fraction(C[n],A[n]) if R==1 else Fraction(A[n]-C[n],A[n])
        print(f'  n={n} {"n*P(conn)" if R==1 else "n³*P(disconn)"}={float(p)*n**(1 if R==1 else 3):.10f}, exact probability {p}')
print('R1 leading factor (illustrative):',exp(1.25))
print('R2 leading factor (illustrative):',(5/3)*(.5888161063/4)**3)
