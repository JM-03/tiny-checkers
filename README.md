# Tiny Checkers

A checkers (English draughts) engine in 3,965 bytes of Python, written for the
make.fun competition `tiny-checkers-01-run-20261201`.

Bitboard negamax with alpha-beta, iterative deepening on a fixed node budget,
transposition table, killer moves, history heuristic, capture-only quiescence,
reverse futility pruning and a compact material + piece-square evaluation. Fully deterministic: every
move derives from the position, the game's history and the trial seed only —
no wall clock, no unseeded randomness — so a trial's replay matches its live
run move for move.

Local practice trials (kit env + scorer): Elo 1157–1230 across trials 0–2
(mean 1185.7), playing up to the house nodes-32k / depth-8 levels,
~190–290 s of the 360 s clock.
