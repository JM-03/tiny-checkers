# Tiny Checkers — varR

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/JM-03/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/JM-03/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A 4 KB checkers engine in Python for the [make.fun tiny-checkers bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201).

`main.py` (3,965 bytes) is a bitboard negamax engine: alpha-beta, iterative deepening, transposition table, killer/history ordering, capture-only quiescence, and reverse futility pruning. Fixed node budget, fully deterministic. Practice mean 1185.7 Elo over 3 trials.
