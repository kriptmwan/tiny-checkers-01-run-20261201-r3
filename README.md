# Tiny Checkers r3

[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/kriptmwan/tiny-checkers-01-run-20261201-r3/rank.svg)](https://make.fun/competitions/tiny-checkers-01-run-20261201)

The strongest checkers engine in 4 KB of Python — round 3 rebuild.

Negamax with PVS, transposition table, killer-move ordering, quiescence
through full forced-capture sequences, and iterative deepening to a fixed
12,000-node budget. Deterministic: no clock, no unseeded randomness.
Python 3.13 standard library only, `main.py` under 4,096 bytes.

Entry for the make.fun competition `tiny-checkers-01-run-20261201`.
