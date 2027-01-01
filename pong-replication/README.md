# Pong replication: DQN baseline

Early replication attempt of the DQN side of Khajehnejad et al. (2024), *Biological Neurons Compete with Deep Reinforcement Learning in Sample Efficiency in a Simulated Gameworld* (arXiv:2405.16946). The paper compares DishBrain neuron cultures to DQN, A2C and PPO on simplified Pong.

**Status:** working baseline, not a verified replication. The environment is my reconstruction because the paper does not fully specify it, and I have not compared my numbers to the paper's or to its OSF code. Every assumption is logged in [DEVIATIONS.md](DEVIATIONS.md).

## Result

DQN, full-state input, 70 episodes per run, 50 seeds, epsilon decay over 300 steps. Early = episodes 1-17, late = 18-70, paired t-test across seeds.

| Metric | Early | Late | p |
|---|---|---|---|
| Hits per episode | 0.41 | 0.57 | < 0.001 |
| % aces | 78.8 | 72.3 | 0.001 |
| % long rallies (3+ hits) | 4.1 | 5.9 | 0.010 |

This is the October run. Its per-episode data was never committed, only the figure. The January re-run below has full data and should be cited instead.

![Learning curve](results/abs_full50.png)

## Re-run, 1 January 2027

Same code and settings, seeds 0-49 again plus 100 new seeds, and two controls. Changes are late minus early, with 95% bootstrap intervals over seeds. Every episode is in `results/pong_rerun_2027-01-01_episodes.csv`, and `python rerun_summary.py` recomputes these numbers.

| Run | Seeds | Hits per episode | Change | % aces | Change |
|---|---|---|---|---|---|
| DQN, full state | 150 | 0.44 to 0.63 | +0.18 [0.13, 0.24] | 77.6 to 71.4 | -6.1 [-8.0, -4.3] |
| Same, the original seeds 0-49 | 50 | 0.40 to 0.66 | +0.27 [0.19, 0.35] | 78.5 to 71.4 | -7.1 [-10.1, -4.2] |
| Same, new seeds 50-149 | 100 | 0.47 to 0.61 | +0.14 [0.07, 0.21] | 77.1 to 71.5 | -5.6 [-8.0, -3.3] |
| No learning (`--lr 0`) | 50 | 0.76 to 0.76 | 0.00 [-0.17, 0.17] | 78.1 to 79.7 | +1.6 [-1.2, 4.4] |
| Difference only (`--diff-only`) | 50 | 0.36 to 0.35 | -0.01 [-0.07, 0.05] | 77.3 to 77.5 | +0.3 [-2.8, 3.2] |

What it shows:

- **The improvement holds up**, including on seeds nobody had looked at. It needs learning: with the learning rate at 0 nothing changes, so it is not a side effect of epsilon decay. The effect is moderate (hits dz = 0.53 over 150 seeds).
- **Hits per episode is a poor measure of skill here.** An untrained network gets 0.76 hits, as many as the trained agent (0.66 on the same seeds, p = 0.16), and always pressing "up" gets 1.0. A paddle stuck in one place misses most balls but sometimes returns many in a row. The clear gain from training is fewer aces: 71% against 80% untrained.
- **Correction: the random-policy baseline was wrong.** I had 0.28 hits and 82% aces from 500 episodes. Over 20,000 episodes it is 0.38 hits, 78% aces and 4% long rallies, so the early DQN is about random, not better than random.

Exact numbers differ between machines and library versions, even with the same seeds (October: 0.41 to 0.57; January: 0.40 to 0.66).

## Bug I fixed

My first build gave the agent only the difference between consecutive states, so it could not see where the ball was relative to the paddle. DQN got worse (15 seeds, hits 0.38 to 0.29, p = 0.021). Adding the current state to the difference fixed it. `--diff-only` gives the broken version. In the January re-run with 50 seeds it did not get worse, it just did not learn (0.36 to 0.35, p = 0.70), so the "got worse" result was probably noise. I have not checked how the original code handles position.

## Caveats

- The effect is modest and noisy. Per-seed mean hits range from about 0.2 to 1.5, and short runs differ across machines. Use the 50-seed numbers.
- A random policy aces 78% of the time here but only about 50% in Kagan's controls, so my environment is harder. Compare changes, not levels.
- Epsilon decay, Adam, MSE, the third conv layer and the Pong dynamics are my choices.
- Stats are paired t-tests across seeds with no correction for three metrics, and the October table has no effect sizes or intervals (the January one does).
- Only full-state input is evaluated. Image mode runs but is untested. A2C, PPO and the DishBrain comparison are not implemented.

## Run it

Run from this folder (`cd pong-replication`). `--obs` is `image`, `full` or `ball`. Smoke test: `python dqn.py --seeds 2 --obs ball --out results\smoke.csv`

## Files

- `pong_env.py`: Gymnasium Pong, 40x40 grid, 3 observation modes
- `dqn.py`: DQN training with the paper's appendix hyperparameters
- `analyze.py`: the paper's three metrics, early vs late, plus a learning curve
- `rerun_summary.py`: recomputes the January 2027 table from the committed episode data
- `DEVIATIONS.md`: every difference from the paper

## Next

Compare to the paper's reported DQN numbers, check the OSF code for input and epsilon, evaluate image mode, add A2C and PPO.

Back to the [project overview](../README.md).
