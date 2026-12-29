"""Tiny independent exact R=1 schedule checks, not production enumeration."""
from fractions import Fraction as Q
from itertools import permutations, product
from collections import Counter

def check(n,k):
    # At R=1 each decisive directed graph is a loopless permutation;
    # every dyad color choice is enumerated, rejecting duplicate colors.
    N=A=B=C=Z=0
    for p in permutations(range(n)):
        if any(i==j for i,j in enumerate(p)):continue
        arcs=[(min(i,j),max(i,j)) for i,j in enumerate(p)]
        z=sum(e*(e-1)//2 for e in Counter(arcs).values())
        for labels in product(range(k),repeat=n):
            slots=set((*dyad,x) for dyad,x in zip(arcs,labels))
            if len(slots)<n:continue
            a=(0,1,0) in slots;b=(2,3,0) in slots
            N+=1;A+=a;B+=b;C+=a and b;Z+=z
    assert N>0 and Q(A,N)==Q(B,N)==Q(2,k*(n-1))
    c=Q(C,N)-Q(A*B,N*N)
    lhs=Q(k*k*(n-1)*(n-2)*(n-3),4)*c
    rhs=Q(n-3,n-1)+Q(2*Z,n*N)
    assert lhs==rhs and c>0
    print(f"n={n}, k={k}, labeled schedules={N}, covariance={c}: PASS")

if __name__=='__main__':
    for n,k in ((4,1),(4,2),(4,3),(4,8),(5,1),(5,2),(5,3),(6,1),(6,2)):
        check(n,k)
