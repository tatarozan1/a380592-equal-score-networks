"""Independent rational bounds and direct Fourier-series sanity checks."""
from fractions import Fraction as F
from math import pi,cos,sin,exp,log
# Bounds on pi and log2 used to establish alpha > log 8.
# Archimedes lower and upper bounds 223/71 < pi < 22/7, and exp(.7)>2.
assert 2*F(223,71)**2/9>F(21,10)
assert sum(F(7,10)**j/F(__import__('math').factorial(j)) for j in range(4))>2
assert F(22,7)**2<10 and F(22,7)**3<32 and F(223,71)**2>9
# Product derivative sign and endpoint/margin estimates:
qmax=F(1,8); q2=F(1,64)
assert 1-6*qmax*qmax-2*qmax*(1+qmax*qmax)>0
assert (1+q2*q2)*(1+q2)/(1-q2)**7<F(5,4)
assert 640*F(4,64)<54
assert (1+q2)/(1-q2)**5<F(5,4)
assert 100*F(2,64)<F(9,2)
assert 512*(F(64,729)+F(1,504))<54
assert F(160,64)/(1-F(1,4096))<F(9,2)
assert sum(2*F(9,11)**(2*j+1)/(2*j+1) for j in range(5))>F(20,9)
assert 72*F(1,10)*(F(6,7)+F(1,5))/F(9,8)**4>F(9,2)
assert 72*F(1,2)/F(9,8)**4>100*F(1,128)
assert 84*F(3,512)<F(9,14)
print('Independent exact rational bounds PASS')

alpha=2*pi*pi/9
def direct_negative_log_curvature(h,x):
    q=exp(-alpha*h)
    a,b,c=1.,0.,0.
    for j in range(1,25):
        z=q**(j*j);p=2*pi*j*x
        a+=2*z*cos(p)
        b-=4*pi*j*z*sin(p)
        c-=8*pi*pi*j*j*z*cos(p)
    return -c/a+(b/a)**2
def Q(g,k,j,gamma):
    h=k*g*g
    return h*direct_negative_log_curvature(h,g*gamma-j/3)-9*(1-6*gamma)
ncase=0
for g in range(1,6):
  for k in range(1,7):
    for j in range(3):
      h=k*g*g
      pts=[1/12+(i/200)/12 for i in range(201)]
      qs=[Q(g,k,j,x) for x in pts]
      assert all(Q(g,k,j,x)<=Q(1,k,0,x)+1e-11 for x in pts[:-1])
      if h>=2:
          assert all(y>x for x,y in zip(qs,qs[1:]))
          assert qs[0]<0
          # high-h q can be tiny, gamma=1/6 endpoint baseline is exactly zero in double.
          assert (qs[-1]>0)==((g-2*j)%6 in (0,1,5))
      elif j==0: assert all(z>0 for z in qs)
      elif j==1: assert qs[0]<0<qs[-1] and all(y>x for x,y in zip(qs,qs[1:]))
      else: assert all(z<0 for z in qs)
      ncase+=1
print(f'Direct Fourier curvature (not Jacobi product), {ncase} phase/leg/g classes: endpoint, monotonicity, worst phase sanity PASS')
def worst_h(t,gamma):return t*direct_negative_log_curvature(t,gamma)
def root(R):
    gamma=1/6-1/(3*(3*R*R+1));base=18/(3*R*R+1)
    lo,hi=1.,2.
    assert worst_h(lo,gamma)>base
    while worst_h(hi,gamma)>base: hi*=2
    for _ in range(100):
        mid=(lo+hi)/2
        if worst_h(mid,gamma)>base:lo=mid
        else:hi=mid
    return (lo+hi)/2
for R in (1,3,10,100,1e6,1e20,1e80):
    t=root(R)
    error=t-(2*log(R)+log(log(R))+log(6))/alpha if R>1 else None
    print(f'R={R:g} t*={t:.10f} near-balance residual={error}')
assert 2<root(3)<3
print('R=3 strict positivity threshold 3, near-balance illustrations stable; not a proof from floating evaluations')
