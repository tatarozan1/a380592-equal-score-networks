#!/usr/bin/env python3
"""Compute the displayed numbers with exact fractions; optionally rebuild figures.

Run: python3 -B figure_data.py
     python3 -B figure_data.py --figures    # requires matplotlib
The stored counts are excerpts of two V5 tables; this is a table consistency
and arithmetic check, not a new enumeration or an analytic proof.
"""
import argparse
import csv
import os
from fractions import Fraction as F
from pathlib import Path

ROOT = Path(__file__).resolve().parent
parser = argparse.ArgumentParser()
parser.add_argument("--figures", action="store_true")
args = parser.parse_args()
points = []
with (ROOT / "seven_team_counts.csv").open(newline="") as fh:
    for row in csv.DictReader(fh):
        n, p, a, s, i, j = (int(row[key]) for key in (
            "n", "common_score", "total_schedules", "ordered_disjoint_decisive_pairs",
            "one_fixture_draw", "both_disjoint_fixtures_draw"))
        q = F(3) - F(p, n - 1)
        disjoint = n * (n - 1) * (n - 2) * (n - 3)  # ordered distinguishable double-league slots
        covariance = F(s, disjoint*a) - (1-q)**2   # complement both decisive indicators
        before, after = F(i, a), F(j, i)  # independent fixed-fixture table
        if (before, after) != (q, q + covariance/q):
            raise SystemExit(f"Two table representations disagree at n={n}, P={p}")
        delta = 100 * (after-before)
        points.append((p, before, after, delta))
        print(f"P={p}: q={before} -> q_after={after}; "
              f"cov={covariance}; delta={float(delta):+.8f} percentage points")
if [p[0] for p in points] != [13,14] or points[0][-1] <= 0 or points[1][-1] >= 0:
    raise SystemExit("Unexpected sign pattern")
print("PASS exact cross-table arithmetic; no enumeration or new proof")

if not args.figures:
    raise SystemExit(0)

# Optional rendering. Put any font cache outside the release folder.
import tempfile
if "MPLCONFIGDIR" not in os.environ:
    os.environ["MPLCONFIGDIR"] = tempfile.mkdtemp(prefix="a380592-mpl-")
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle
from math import sin, cos, pi

INK = "#14263c"
MUTED = "#50647a"
BLUE = "#176e87"
ORANGE = "#ae5729"
PAPER = "#f9fafb"
GRID = "#d7e0e7"
WHITE = "#ffffff"
plt.rcParams.update({
    "font.family":"DejaVu Sans",
    "font.size":13,
    "text.color":INK,
    "axes.labelcolor":INK,
    "axes.edgecolor":GRID,
    "xtick.color":MUTED,
    "svg.fonttype":"none",
    "figure.facecolor":PAPER,
})

def txt(fig, x, y, text, size=14, color=INK, weight="normal", **kwargs):
    return fig.text(x,y,text,fontsize=size,color=color,fontweight=weight,
                    ha="left",va="center",**kwargs)

def box(fig,x,y,w,h,face=WHITE,line=GRID):
    fig.add_artist(FancyBboxPatch((x,y),w,h,transform=fig.transFigure,
                    boxstyle="round,pad=0.012,rounding_size=0.014",
                    facecolor=face,edgecolor=line,zorder=-2,linewidth=1))

def save(fig, stem, title, description):
    # Text remains text in SVG; PNG is convenient for announcements.
    fig.savefig(ROOT / (stem+".svg"), metadata={"Title":title,
                  "Description":description,"Date":None})
    fig.savefig(ROOT / (stem+".png"), dpi=160,
                metadata={"Title":title,"Description":description})
    plt.close(fig)

# 1: exact finite example. Use one zero-centered scale rather than a plot
# of substantially different baseline probabilities on cropped axes.
fig = plt.figure(figsize=(12.8,8.2))
txt(fig,.055,.944,"EQUAL-SCORE LEAGUES  /  EXACT EXAMPLE",12,BLUE,"bold")
txt(fig,.055,.884,"One point, opposite dependence",30,INK,"bold")
txt(fig,.055,.830,"Uniform result sequences  ·  3–1–0 scoring  ·  7 teams  ·  2 matches per pair",14,MUTED)
box(fig,.055,.705,.89,.081)
txt(fig,.073,.747,"Observe a draw in  A–B",16,INK,"bold")
txt(fig,.405,.747,"→",22,BLUE,"bold")
txt(fig,.485,.747,"Does a draw in  C–D  become more likely?",15,INK)
txt(fig,.055,.651,"EVERY TEAM FINISHES ON",10,MUTED,"bold")
txt(fig,.50,.651,"CHANGE IN P(C–D DRAWS)  ·  PERCENTAGE POINTS",10,MUTED,"bold")
for (p,before,after,delta),y,color in zip(points,(.538,.365),(BLUE,ORANGE)):
    txt(fig,.055,y+.052,f"{p} points",23,INK,"bold")
    txt(fig,.055,y-.010,f"{100*float(before):.2f}%  →  {100*float(after):.2f}%",20,color,"bold")
    txt(fig,.055,y-.056,"Before vs. after learning A–B drew",11,MUTED)
ax=fig.add_axes([.50,.267,.445,.350])
ax.set_facecolor(PAPER)
ax.set_xlim(-1.06,1.06); ax.set_ylim(-.55,1.10)
ax.set_yticks([])
ax.set_xticks([-1,-.5,0,.5,1],labels=["−1","−0.5","0","+0.5","+1"])
ax.tick_params(axis="x",length=0,pad=9,labelsize=12)
ax.spines[["top","left","right","bottom"]].set_visible(False)
ax.grid(axis="x",color=GRID,linewidth=.8,zorder=0)
ax.axvline(0,color=INK,linewidth=1.6,zorder=0)
for (p,before,after,delta),y,color in zip(points,(.752,-.063),(BLUE,ORANGE)):
    d=float(delta)
    ax.plot([0,d],[y,y],color=color,lw=5,solid_capstyle="round")
    ax.scatter([d],[y],s=160,c=color,edgecolors=PAPER,linewidths=1.5,zorder=4)
    ax.text(d,y+.16,(f"+{d:.3f}" if d>=0 else f"−{-d:.3f}"),
            color=color,fontweight="bold",fontsize=17,ha="center")
box(fig,.055,.087,.89,.095)
txt(fig,.073,.153,"PROVED BEYOND THIS EXAMPLE",10,BLUE,"bold")
txt(fig,.073,.112,"For n ≥ 500: positive at P = 2n − 1, negative at P = 2n (a sufficient bound).",13,INK)
txt(fig,.055,.038,"Four different teams. Two different conditioning events. A mathematical model, not a match forecast.",11,MUTED)
save(fig,"one_point_reversal","One point, opposite dependence",
     "Exact example conditioned on every team finishing on 13 or 14 points in the uniform seven-team double-league model. Before and after observing a disjoint draw: 83.33 to 84.07 percent, or 66.67 to 66.35 percent, respectively.")

# 2: two *different endpoints* in double league. Graphs are schematic and
# not empirical estimates. Bars share a 0..1 axis and show limiting values.
fig=plt.figure(figsize=(12.8,8.2))
txt(fig,.055,.944,"EQUAL-SCORE LEAGUES  /  TWO ENDPOINT LIMITS",12,BLUE,"bold")
txt(fig,.055,.884,"Same degree. Different cycle laws.",28,INK,"bold")
txt(fig,.055,.830,"Uniform double league, 3–1–0 scoring. Every team has common score P and two rare fixtures.",14,MUTED)
cards=[(.055, BLUE, "LOWER END", "P = 2n − 1", "Decisive fixtures",
        "Directed win–loss cycles",F(1,2)),
       (.516,ORANGE,"UPPER END", "P = 3n − 4", "Drawn fixtures",
        "Undirected draw cycles",F(2,3))]
for x,color,side,score,rare,kind,prob in cards:
    box(fig,x,.409,.429,.349)
    txt(fig,x+.022,.718,side,10,color,"bold")
    txt(fig,x+.022,.667,score,24,INK,"bold")
    txt(fig,x+.022,.608,rare,17,INK,"bold")
    txt(fig,x+.022,.565,kind,13,MUTED)
    txt(fig,x+.022,.448,"Schematic cycle",10,MUTED)
    ac=fig.add_axes([x+.278,.47,.132,.195])
    ac.set_axis_off(); ac.set_aspect("equal"); ac.set_xlim(-1.25,1.25); ac.set_ylim(-1.25,1.25)
    pts=[(cos(pi/2+2*pi*i/5),sin(pi/2+2*pi*i/5)) for i in range(5)]
    for i in range(5):
        ac.add_patch(FancyArrowPatch(pts[i],pts[(i+1)%5],
            arrowstyle="-|>" if prob == F(1,2) else "-",
            color=color, mutation_scale=13, linewidth=2,
            shrinkA=8,shrinkB=8))
    for px,py in pts:
        ac.add_patch(Circle((px,py),.125,color=WHITE,ec=color,lw=2))
txt(fig,.055,.349,"Probability that two specified teams share a rare-result component",16,INK,"bold")
txt(fig,.055,.305,"Limit as the number of teams n tends to infinity",12,MUTED)
ax=fig.add_axes([.30,.138,.645,.145]); ax.set_facecolor(PAPER)
ax.set_xlim(0,1.01); ax.set_ylim(-.42,1.42)
ax.set_yticks([]); ax.set_xticks([0,.25,.5,.75,1],labels=["0%","25%","50%","75%","100%"])
ax.tick_params(axis="x",length=0,pad=7,labelsize=10)
ax.spines[["top","left","right","bottom"]].set_visible(False)
ax.grid(axis="x",color=GRID,lw=.8,zorder=0)
for (_,color,side,score,rare,kind,prob),y in zip(cards,(1,0)):
    ax.barh(y,float(prob),height=.36,color=color,zorder=2)
    ax.text(float(prob)+.019,y,str(prob),ha="left",va="center",fontweight="bold",fontsize=17,color=color)
txt(fig,.055,.255,"Lower · decisive",12,BLUE,"bold")
txt(fig,.055,.179,"Upper · drawn",12,ORANGE,"bold")
txt(fig,.055,.046,"These are opposite score endpoints, not the adjacent-score comparison in Figure 1. Limit laws, not sampled percentages.",10.7,MUTED)
save(fig,"two_endpoint_cycles","Same degree. Different cycle laws.",
     "Under the uniform double-league model, conditional on the two opposite scores one point inward from either endpoint, two fixed clubs share a rare-result component with limiting probabilities 1/2 (decisive cycles at lower score) and 2/3 (draw cycles at upper score).")
print("Wrote two PNG figures and matching SVGs.")
