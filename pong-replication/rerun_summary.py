"""Summarise the 1 Jan 2027 re-run. Run from this folder: python rerun_summary.py
Reads results/pong_rerun_2027-01-01_episodes.csv (every episode of every seed).
Early = episodes 1-17, late = 18-70. The unit is the seed: paired t-test on per-seed means,
95% CI from 10,000 bootstrap resamples of seeds, dz = mean difference / SD of differences.

How the episodes were made (one command per row; the runs were split over several processes):
    python dqn.py --obs full --eps-decay-steps 300 --seeds 150
    python dqn.py --obs full --eps-decay-steps 300 --seeds 50 --lr 0          (no learning)
    python dqn.py --obs full --eps-decay-steps 300 --seeds 50 --diff-only     (diff only)
"""
import numpy as np
import pandas as pd
from scipy import stats

D = pd.read_csv("results/pong_rerun_2027-01-01_episodes.csv")


def summary(d):
    d = d.assign(ace=(d.hits == 0) * 100.0, long3=(d.hits >= 3) * 100.0, long4=(d.hits > 3) * 100.0, late=d.episode > 17)
    g = d.groupby(["seed", "late"])[["hits", "ace", "long3", "long4"]].mean().unstack()
    rng = np.random.default_rng(1)
    for m, name in (("hits", "hits per episode"), ("ace", "% aces"), ("long3", "% rallies with 3+ hits"), ("long4", "% rallies with >3 hits")):
        e, l = g[(m, False)], g[(m, True)]
        x = (l - e).values
        lo, hi = np.percentile(rng.choice(x, (10000, len(x))).mean(1), [2.5, 97.5])
        print(f"  {name:24s} {e.mean():7.3f} -> {l.mean():7.3f}  diff {x.mean():+7.3f} [{lo:+.3f}, {hi:+.3f}]"
              f"  dz {x.mean() / x.std(ddof=1):+.2f}  p {stats.ttest_rel(l, e).pvalue:.2g}")


FULL, NONE, DIFF = "learning, full state", "no learning (lr 0)", "learning, diff only"
for title, run, lo, hi in (("full state, seeds 0-49", FULL, 0, 50), ("full state, seeds 50-149 (new)", FULL, 50, 150),
                           ("full state, all 150 seeds", FULL, 0, 150), ("no learning, seeds 0-49", NONE, 0, 50),
                           ("diff only, seeds 0-49", DIFF, 0, 50)):
    print(title)
    summary(D[(D.run == run) & (D.seed >= lo) & (D.seed < hi)])
