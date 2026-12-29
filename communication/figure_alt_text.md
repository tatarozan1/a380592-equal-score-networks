# Figures: accessible captions and provenance

## one_point_reversal.png / .svg

**EN:** Uniform seven-team double round-robin match-outcome sequences, scored 3–1–0, conditioned on every team having one specified common score. A–B and C–D have four different teams. At a common score of 13, after learning that A–B drew, C–D’s draw probability increases from 83.33% to 84.07% (+0.737 percentage points). At 14, it decreases from 66.67% to 66.35% (−0.314 percentage points). The bars show the changes on the same zero-centered horizontal scale. The finite theorem guarantees the corresponding sign reversal in the double league at scores 2n−1 and 2n when n≥500 (sufficient, not asserted sharp). The seven-team numbers are exact, not forecasts.

**TR:** Eşit olasılıklı, yedi takımlı, çift devreli 3-1-0 ligde herkesin aynı belirli puanla bitirdiği durumlar. A–B ve C–D maçları dört farklı takımdan oluşuyor. Herkes 13 puandaysa A–B beraberliği bilinince C–D beraberlik ihtimali %83,33'ten %84,07'ye çıkar (+0,737 yüzde puan); 14 puandaysa %66,67'den %66,35'e iner (−0,314 yüzde puan). Değişimler aynı sıfır merkezli yatay eksende gösterilmiş. Çift devreli ligde n≥500 için 2n−1 ve 2n ortak puanlarında bu işaret değişimi ispatlanıyor; eşik yeterli, optimal olduğu ileri sürülmüyor. Bunlar gerçek maç tahmini değil.

**Data:** [seven_team_counts.csv](seven_team_counts.csv) excerpts stored rows n=7, P=13,14 from two computations. The columns of aggregate marked decisive pairs are from the V5 A3 exact table; the single- and double-draw columns from the V5 coordinator’s independent fixed-fixture table. See `../evidence/v5/Root/cov_n7.csv` and `../evidence/v5/A3/conditional.csv` for included records. `figure_data.py` checks both representations with fractions. It does not recreate the exact count itself.

## two_endpoint_cycles.png / .svg

**EN:** Different endpoint layers of the uniform double 3–1–0 league, each with degree two in the rare-result graph. The common score 2n−1 at the lower end yields directed decisive cycles (one win and one loss per team). Score 3n−4 at the upper end yields undirected draw cycles (two draws per team). Schematic cycles illustrate only the edge type. A shared 0–100% scale compares limiting probabilities, as n grows without bound, that two fixed distinct teams lie in the same rare-result component: 1/2 below, 2/3 above. These are theoretical limits, not observed frequencies.

**TR:** Eşit olasılıklı, çift devreli 3-1-0 ligde ortak puanın iki zıt uç dilimi gösteriliyor. Alt uçta 2n−1 puan, takım başına bir galibiyet ve bir mağlubiyetle yönlü kesin sonuç döngülerini; üst uçta 3n−4 puan, takım başına iki beraberlikle yönsüz beraberlik döngülerini oluşturuyor. Çizimler yalnızca bağlantı tipini açıklıyor. İki belirli farklı takımın aynı bileşende bulunma olasılığı takım sayısı sonsuza giderken altta 1/2, üstte 2/3 limitine ulaşıyor. Barlar aynı %0–100 ekseninde. Bunlar simülasyon sıklıkları değil, teorik limitlerdir.

**Data:** exact theoretical fractions 1/2 and 2/3 in the paper’s boundary-component theorem. The rendering script uses rational fractions (not a graph simulation); the small pentagons are schematics, not finite-n probability estimates.

## Rebuild

```sh
python3 -B figure_data.py         # Python standard library, fraction checks
python3 -B figure_data.py --figures # optional Matplotlib rendering
```

Run in this directory. Both PNGs are 2048×1312 pixels. SVG files preserve searchable labels. Figure colors are accompanied by sign, words, distinct score labels and arrows, so color is not the only distinction.

- one_point_network.png/svg: 12 clubs, double round robin, scoreboard conditioned on every club having 23 or 24 points. Weak (directions forgotten) and strong (winner-to-loser directed mutual reachability) connectivity both 29.09% at 23; 99.9992% weak, 4.17% strong at 24. Exact labeled schedule counts, not simulation.
