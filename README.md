[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/sanqiy/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/sanqiy/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

# Tiny Checkers Engine

A checkers engine in one readable Python file (`main.py`, 4,006 bytes):
64-bit bitboards, alpha-beta search with a transposition table, killer
moves and capture quiescence, iterative deepening to depth 16 on a fixed
budget of 18,000 nodes a move. No clock, no randomness: the same position
always gets the same move.

It plays the [make.fun](https://make.fun) tiny-checkers bounty
(tiny-checkers-01-run-20261201) through the env at `MAKEFUN_ENV_URL`:
`POST /game` serves the game in play, `POST /move` plays a move.

Run the tests with Python 3.13: `python3 tests/test_main.py`.
