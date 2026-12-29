#!/usr/bin/env python3
"""Exact fractions for the 12-club graphical comparison; optional Matplotlib rendering."""
from pathlib import Path
from fractions import Fraction as F
from math import comb
import csv,sys
ROOT=Path(__file__).resolve().parent
CHECK=ROOT.parent/'structure_checks'
from collections import defaultdict
data=defaultdict(dict)
with (CHECK/'discovery/A3_fixed_score_totals.csv').open() as f:
    reader=csv.DictReader(f)
    for row in reader:
        # exact archived fixed-score count
        data[int(row['R'])][int(row['n'])]=int(row['A'])
regular=CHECK/'final_extension/A3/strong_regular_count.py'
import importlib.util
spec=importlib.util.spec_from_file_location('regular',regular)
module=importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
def connected(A,n):
    C=[0]
    for m in range(1,n+1):
        C.append(A[m]-sum(comb(m-1,j-1)*C[j]*A[m-j] for j in range(1,m)))
    return C[n]
records=[]
for R in (1,2):
    A=data[R].copy(); A.update({0:1,1:0,2:2 if R==1 else 0,3:16 if R==1 else 10})
    w=connected(A,12)
    regular_totals=[1]+[module.count(2,((2,2),)*n) for n in range(1,13)]
    s=w if R==1 else connected(regular_totals,12)
    records.append((22+R,A[12],w,s))
assert records==[(23,562119540928,163499212800,163499212800),(24,484975117503418379523400,484971238954399285313280,20225621007958407148800)]
for p,a,w,s in records: print(f'P={p} total={a} weak={F(w,a)} ({100*float(F(w,a)):.10f}%) strong={F(s,a)} ({100*float(F(s,a)):.10f}%)')
print('PASS exact topology fractions from fixed-score counts and fresh regular residual DP')
if '--figures' in sys.argv:
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    fig,ax=plt.subplots(figsize=(10.8,6.2),dpi=180)
    fig.patch.set_facecolor('#f9f7f2'); ax.set_facecolor('#f9f7f2')
    fig.subplots_adjust(left=.12,right=.965,bottom=.19,top=.73)
    x=[0,1]; w=[100*float(F(r[2],r[1])) for r in records]; s=[100*float(F(r[3],r[1])) for r in records]
    for vals,offset,color,name in [(w,-.17,'#126d72','Weak connectivity'),(s,.17,'#c15332','Strong directed connectivity')]:
        bars=ax.bar([v+offset for v in x],vals,width=.30,color=color,label=name)
        for b,val in zip(bars,vals):
            ax.text(b.get_x()+b.get_width()/2,b.get_height()+2.0,f'{val:.4f}%' if val>99 else f'{val:.2f}%',ha='center',fontsize=12,color=color,fontweight='bold')
    ax.set(xlim=(-.55,1.55),ylim=(0,112),xticks=x,xticklabels=['23 points','24 points'],yticks=[0,25,50,75,100],yticklabels=['0%','25%','50%','75%','100%'])
    ax.grid(axis='y',alpha=.18);ax.set_axisbelow(True)
    for k in ['left','right','top']:ax.spines[k].set_visible(False)
    ax.spines['bottom'].set_color('#b7b7b2');ax.tick_params(length=0,labelsize=13,pad=9)
    ax.legend(loc='upper center',bbox_to_anchor=(.5,1.12),ncol=2,frameon=False,fontsize=12)
    fig.text(.08,.94,'ONE POINT, TWO OPPOSITE NETWORK EFFECTS',fontsize=14,color='#126d72',fontweight='bold')
    fig.text(.08,.865,'A connected league is not necessarily mutually reachable.',fontsize=21,fontweight='bold',color='#1e292a')
    fig.text(.08,.807,'12 teams • double round robin • all clubs finish on the specified score',fontsize=13,color='#45565a')
    fig.text(.08,.075,'Exact conditional counts, not simulation or real-match forecasting.',fontsize=11,color='#45565a')
    fig.text(.08,.035,'Weak: forget win/loss directions. Strong: every club can reach every other via directed wins.',fontsize=10,color='#45565a')
    fig.savefig(ROOT/'one_point_network.png',dpi=180)
    fig.savefig(ROOT/'one_point_network.svg')
