"""Exact finite assembly sanity tests. No fresh large counting or extrapolation."""
from collections import Counter
from itertools import product
from math import comb, factorial
from fractions import Fraction
from pathlib import Path
import csv
from functools import cache

@cache
def C(n,r): # binomial with a safe out-of-range value
    return comb(n,r) if 0<=r<=n else 0

def direct_A(n,k,R):
    """Tiny score-pruned independent enumeration of labeled slots."""
    slots=[(i,j) for i in range(n) for j in range(i+1,n) for _ in range(k)]
    target=k*(n-1)+R
    init=(0,)*n
    remain=[k*(n-1)]*n
    Ans=0
    def rec(t,points):
        nonlocal Ans
        if t==len(slots):
            if all(p==target for p in points):Ans+=1
            return
        i,j=slots[t];remain[i]-=1;remain[j]-=1
        for x,y in ((1,1),(3,0),(0,3)):
            points[i]+=x;points[j]+=y
            if all(points[u]<=target<=points[u]+3*remain[u] for u in (i,j)):
                rec(t+1,points)
            points[i]-=x;points[j]-=y
        remain[i]+=1;remain[j]+=1
    rec(0,list(init));return Ans

for n,v in ((3,10),(4,822)):
    a=direct_A(n,2,2); assert a==v
    print(f'direct labeled n={n}, k=R=2: A_n={a} PASS')

root=Path(__file__).resolve().parents[2]
records={}
with (root/'discovery/A3_fixed_score_totals.csv').open() as f:
    for row in csv.DictReader(f):
        if int(row['R'])==2:records[int(row['n'])]=int(row['A'])
A=[1,0,0,10]+[records[n] for n in range(4,12)]
D=[Counter({():1})];connected=[0]
# Count entire sorted partition-of-n by exact component assembly at vertex 1.
for n in range(1,len(A)):
    cn=A[n]-sum(C(n-1,j-1)*connected[j]*A[n-j] for j in range(1,n))
    assert cn>=0;connected.append(cn)
    parts=Counter()
    for j in range(1,n+1):
        for sizes,c in D[n-j].items():
            count=C(n-1,j-1)*connected[j]*c
            if count:parts[tuple(sorted(sizes+(j,)))]+=count
    D.append(parts);assert sum(parts.values())==A[n]

def falling(n,t):return factorial(n)//factorial(n-t)
def moment(n,r,s): # exact raw number times E binom(X_3,r) binom(X_4,s)
    t=3*r+4*s
    if t>n:return 0
    # Sequential label blocks with factorial correction
    labels=falling(n,t)//(factorial(3)**r*factorial(4)**s*factorial(r)*factorial(s))
    return labels*connected[3]**r*connected[4]**s*A[n-t]

assert connected[3]==10 and connected[4]==822
num_checks=0
for n in range(3,len(A)):
    for r,s in product(range(4),range(4)):
        brute=sum(C(part.count(3),r)*C(part.count(4),s)*weight for part,weight in D[n].items())
        assert brute==moment(n,r,s);num_checks+=1
    # probability numerators: total disconn vs first two expected counts
    disc=A[n]-connected[n]
    first=moment(n,1,0);second=moment(n,0,1)
    U5=sum(weight for part,weight in D[n].items() if len(part)>=2 and min(part)>=5)
    yy2=moment(n,2,0)+moment(n,0,2)+moment(n,1,1)
    if n>4: assert -(yy2)<=disc-first-second<=U5
    for r in range(1,4):
        # Exact factorial moment minus count having >=r islands
        many_islands=sum(weight for part,weight in D[n].items() if part.count(3)>=r)
        h=moment(n,r,0)
        assert 0<=h-many_islands<=(r+1)*moment(n,r+1,0)
    # exact next-island count, and 2-block term from j=4
    no3=sum(weight for part,weight in D[n].items() if len(part)>=2 and min(part)>=4)
    if n>8:
        assert D[n][(4,n-4)]==C(n,4)*connected[4]*connected[n-4]
    if n>=6:
        no3frac=Fraction(no3,disc)
        print(f'n={n}: fragmentation types '+str(dict(D[n]))+
              f'; given disconnected P(no3)={no3frac} (n×P={n*float(no3frac):.6g})')
print(f'{num_checks} direct partition-law vs mixed binomial moment identities PASS')
assert D[9][(3,3,3)]==280000
assert sum(c for p,c in D[9].items() if len(p)>=3)==280000
print('n=9, three independent labeled 3-team islands count 280000 PASS')
p=.5888161063
l3=10/6*(p/4)**3;l4=822/24*(p/4)**4
print(f'Illustration only: lambda3={l3:.12g}, lambda4={l4:.12g}, ratio={l4/l3:.12g}, lambda3²/2={l3*l3/2:.12g}')
