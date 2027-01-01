# Deviations from the original paper

Replication of Khajehnejad et al. (2024), "Biological Neurons Compete with Deep Reinforcement Learning in Sample Efficiency in a Simulated Gameworld" (arXiv:2405.16946).

Log every place this replication differs from the paper or its released code. Add a row when you make the change, not afterward.

## Environment

| Item | Original | Replication | Why it matters |
|------|----------|-------------|----------------|
| PyTorch | 1.8.1 | 2.14.0 | API and default behavior changes |
| Game environment | OpenAI Gym | Gymnasium 1.4.0 | Different reset/step signatures |
| Python | not stated | 3.12 | |
| Hardware | 2.3 GHz quad-core Intel i5 | (fill in) | Speed only |

## Setup

| Item | Original | Replication | Reason |
|------|----------|-------------|--------|
| Episodes per run | 70 | 70 | Same |
| Seeds | 150 | 50 (October run); 150 (January 2027 re-run) | Fewer seeds; 15-seed runs were too noisy to cite |
| Input designs | image, paddle+ball position, ball position | full-state vector evaluated; image runs but is unevaluated; ball mode smoke-tested only | Time |
| Algorithms | DQN, A2C, PPO | DQN only | A2C and PPO not implemented |
| Hyperparameters | per paper appendix A.4 | per appendix A.4 where stated; Adam, MSE, third conv layer and epsilon schedule are my choices | Paper silent |

## Code and data

- Source of original code and data: (OSF link from the paper's Code Availability section)
- Date downloaded:
- Original code found and used: yes / no
- Parts rebuilt from the appendix instead:

## Pong environment

The paper describes the environment only as a simplified Pong rendered as a 40x40 grayscale image. Note every assumption made where the paper or code is silent (ball speed, paddle size, reward structure, episode termination).

- Grid: 40x40. Paddle height 8 cells, in column 1; a miss is the ball reaching the paddle column (x = 1) without the paddle covering its row. (Corrected 1 Jan 2027: this used to say column 0. The code has always used `bx <= 1`.)
- Ball: starts at x=38 moving left at 1 cell/step, vertical speed +/-1 chosen at random; bounces off top, bottom and right walls.
- Paddle: moves 1 cell/step. Actions are stay / up / down. Start row is random.
- Paddle hit: ball reverses and the new vertical direction is re-randomized (+/-1). The paper does not say how angle changes.
- Reward: +1 per step survived (episode length). The paper does not give its reward function in the text I read.
- Episode = one rally. It ends at the first miss, or at a 1000-step cap that I added.
- Observations (current default, see Oct 15 section): image = current frame plus difference of the last two frames (2 channels). Full = 4-d [ball x, ball y, paddle top, paddle bottom] current state concatenated with its difference. Ball = 2-d [y segment 1-8, x], same construction. The original diff-only build is available via `--diff-only`.
- Network (image): 3 conv layers (1-16-32-32 channels, kernels 5/4/4, stride 2), then a 512-unit linear layer. The paper gives kernels {5,4}, stride 2, hidden 512; the third conv layer and channel counts are my guess.
- Optimizer is Adam and loss is MSE. Neither is stated in the paper as far as I checked.
- Epsilon-greedy decays linearly from 1.0 to 0.05. The schedule is my assumption; code default is 2000 steps, results below use 300 (`--eps-decay-steps 300`).
- Target network syncs every 10 environment steps; one gradient step per environment step once the buffer holds a batch.
- Sanity check (random policy, 500 episodes): 0.28 mean hits, 82% aces, 2% long rallies. **Corrected 1 Jan 2027:** over 20,000 episodes it is 0.38 hits, 78% aces, 4% long rallies. None of 80 repeat batches of 500 episodes came out as low as 0.28, so the old number is not chance, and I do not know what produced it. A hand-written tracking policy reaches the 1000-step cap.

## Results differences

50-seed run: full-state, current + diff input, epsilon decay 300, early = episodes 1-17, late = 18-70. I have not entered the paper's DQN numbers yet.

| Metric | Paper (DQN) | Mine, early to late | Notes |
|---|---|---|---|
| Hits per rally | not compared | 0.41 to 0.57 | Random policy 0.38 (corrected) |
| % aces | not compared | 78.8 to 72.3 | Random 78% (corrected); Kagan controls about 50% |
| % long rallies | not compared | 4.1 to 5.9 | I count 3+ hits, the paper counts more than 3 |

Stats: paired t-tests across seeds, seeds treated as independent, no multiple-comparison correction, no effect sizes yet.

## Other changes

-

## Observation change (Oct 15)

- The first build used frame/vector differences only, with no absolute positions. With eps decay 300 and 15 seeds, hits per episode went 0.38 -> 0.29 (p=0.021). The agent got worse.
- Current default adds the current state to the difference (image: 2 channels; vector modes: current + diff concatenated). `--diff-only` restores the old behavior. This is my fix and is not confirmed against the paper's code (check OSF).
- With absolute state (full, 15 seeds, eps decay 300): hits 0.44 -> 0.60 (p=0.043), aces 80% -> 71% (p=0.002), long rallies 4.3% -> 6.4% (p=0.09, not significant). Effect size varies between machines and seeds. Image mode has not been tested.
- Epsilon decay was set to 300 steps for these tests (`--eps-decay-steps 300`). The code default is still 2000.

## Re-run (1 Jan 2027)

- Same code, `--obs full --eps-decay-steps 300`, Python 3.13, PyTorch 2.12.1, Gymnasium 1.4.0, NumPy 2.5.3, CPU, one thread per process. The October run used PyTorch 2.14.0.
- 150 seeds, as in the paper. With the paper's long-rally threshold (more than 3 hits), long rallies go 3.0% -> 4.3% (+1.3 [0.5, 2.1]).
- The `--diff-only` result from Oct 15 (0.38 -> 0.29, p=0.021, 15 seeds) did not repeat: 0.36 -> 0.35 with 50 seeds (p=0.70), and 0.38 -> 0.32 with the first 15 (p=0.08).
- New control: `--lr 0`, 50 seeds, no change from early to late. Full table in README.md.
