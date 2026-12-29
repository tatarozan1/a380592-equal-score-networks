from fractions import Fraction as Q
n=500
a=Q(8*n,2*n-49)
b=-Q(n,6)+Q(21*n,Q(n,3)-49)
margin=7*Q(4*n-84,13*n+36)-Q(12,n)-2
assert (a,b,margin)==(Q(4000,951),Q(6250,1059),Q(5723,204250))
assert a<6 and b<6 and margin>0 and Q(n,3)-49>0
# g(t)=-t/6+(8n+13t)/(2n-49-(5/3)t).
# (fractional-linear part)'=(13*(2n-49)+(5/3)*8n)/den^2>0,
# and second derivative=2*(5/3) times numerator/den^3>0.
assert 13*(2*n-49)+Q(5,3)*8*n>0
# Derivative of 7(4n-84)/(13n+36) is 7(4*36+13*84)/(13n+36)^2>0.
assert 4*36+13*84>0
print('n500 rational endpoints',a,b,'margin',margin,'PASS')
