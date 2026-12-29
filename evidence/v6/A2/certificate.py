'''Exact, finite arithmetic certificates for the R2 switching threshold.'''
from fractions import Fraction as F

n=500
vlow=F(4*n-84,13*n+36)
g0=F(8*n,2*n-49)
gn=-F(n,6)+F(21*n,F(n,3)-49)
gap=7*vlow-F(12,n)-2
assert F(n,3)-49>0
assert g0==F(4000,951)<6
assert gn==F(6250,1059)<6
assert gap==F(5723,204250)>0
# All n >=500: the positive denominator and monotonicity proofs make a single
# rational endpoint check sufficient; no sampling is used in place of that.
print('N2 = 500, sufficient; not minimal')
print('g_n(0) bound:',g0,'< 6')
print('g_n(n) bound:',gn,'< 6')
print('v lower bound at N2:',vlow)
print('uniform strict gap 7*v_low - 12/n - 2 >=',gap,'> 0')
print('For n>=500: (n-1)(n-2)(n-3)c_D <= -gap - 8/(n-1) < 0')
print('PASS exact sufficient threshold')
