#!/usr/bin/env python3
"""Compare reported numerical outputs, not the underlying third-party programs."""
from pathlib import Path
import csv,json
R=Path(__file__).resolve().parents[1]
with (R/'external/sah_common_scores_11_13.csv').open() as f:
 rows=list(csv.DictReader(f))
published={(int(x['n']),int(x['common_score'])):int(x['reported_count']) for x in rows}
assert len(rows)==len(published)==36
ours={}
with (R/'v5/A3/n11.csv').open() as f:
 for row in csv.DictReader(f):
  assert int(row['n'])==11
  ours[(11,int(row['P']))]=int(row['A'])
with (R/'v4/A1_Score_Histogram/score_distribution.csv').open() as f:
 for row in csv.DictReader(f):
  assert int(row['teams'])==12
  ours[(12,int(row['common_score']))]=int(row['exact_count'])
series=dict(tuple(map(int,s.split())) for s in (R/'v4/A2_Direct/SERIES_1_TO_13.txt').read_text().splitlines())
for n in (11,12,13):
 keys={(n,p) for p in range(2*(n-1),3*(n-1)+1)}
 assert keys=={key for key in published if key[0]==n}
 if n<=12:
  assert keys=={key for key in ours if key[0]==n}
  assert all(ours[key]==published[key] for key in keys)
  assert sum(ours[key] for key in keys)==series[n]
  print(f'n={n}: {n}/{n} common-score cells agree exactly')
 else:
  direct=int(json.loads((R/'v4/A2_Direct/n13/results_L38/n13.json').read_text())['integer'])
  assert sum(published[key] for key in keys)==direct==series[13]
  print(f'n=13: sum of all 13 reported cells matches archived L38 integer {direct}; no local histogram comparison')
a14=int(json.loads((R/'v5/A1/EXACT14.json').read_text())['exact'])
assert int((R/'external/sah_reported_a14.txt').read_text())==a14
print(f'n=14: separately reported total matches {a14}; no score-bin comparison')
