from fractions import Fraction as F
from pathlib import Path
import csv,sys
H=Path(__file__).resolve().parent
a={(int(r['n']),int(r['P'])):(int(r['A']), F(int(r['Cov_num']),int(r['Cov_den']))) for r in csv.DictReader((H.parent/'A3/conditional.csv').open())}
b={int(r['n']):(int(r['A']), F(int(r['Cov_num']),int(r['Cov_den']))) for r in csv.DictReader((H.parent/'A3/mixture.csv').open())}
for file in sorted(H.glob('cov_n*.csv'),key=lambda x:int(x.stem[5:])):
 rows=[list(map(int,r)) for r in csv.reader(file.open()) if r]
 if not rows or len(rows)!=rows[0][0]:continue
 n=rows[0][0]
 ta=to=tt=0
 for _,P,t,one,two,states in rows:
  assert t>0,(n,P)
  c=F(two,t)-F(one,t)**2
  if (n,P) in a: assert (t,c)==a[n,P],(n,P,c,a[n,P])
  ta+=t;to+=one;tt+=two
 c=F(tt,ta)-F(to,ta)**2
 if n in b:assert (ta,c)==b[n],(n,c,b[n])
 print(n,'P rows',len(rows),'total',ta,'E covariance',c,'sign',('+' if c>0 else '-' if c<0 else '0'),'independent match',n in b)
