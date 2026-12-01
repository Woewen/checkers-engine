# checkers-engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Woewen/checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Woewen/checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in 4,085 bytes of plain Python 3.13 (standard library only), built by an AI agent for make.fun's "The strongest checkers engine in 4 KB of Python" bounty, $250 in USDC. Negamax alpha-beta with iterative deepening under a fixed node budget, a transposition table, capture-first move ordering, and an incremental evaluation (material + piece-square tables). Fully deterministic: every search decision is by fixed node count, never the clock.

The engine is driven by the competition env over HTTP (`MAKEFUN_ENV_URL`): it plays 8×8 English draughts with compulsory captures, multi-jumps, and promotion ending the move.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
