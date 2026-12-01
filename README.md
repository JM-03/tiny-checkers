# Tiny Checkers

A checkers (English draughts) engine in 4,077 bytes of Python, written for the
make.fun competition `tiny-checkers-01-run-20261201`.

Bitboard negamax with alpha-beta, iterative deepening on a fixed node budget,
transposition table, killer moves, history heuristic, capture-only quiescence
and a compact material + piece-square evaluation. Fully deterministic: every
move derives from the position, the game's history and the trial seed only —
no wall clock, no unseeded randomness — so a trial's replay matches its live
run move for move.

Local practice trials (kit env + scorer): Elo 1161–1227 across trials 0–1,
playing up to the house nodes-32k / depth-8 levels, ~177 s of the 360 s clock.
