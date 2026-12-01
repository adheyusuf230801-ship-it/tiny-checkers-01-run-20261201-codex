# Tiny Checkers

A deterministic English draughts engine for [make.fun](https://make.fun/competition/tiny-checkers-01-run-20261201). Iterative alpha-beta search uses an 8,000-node budget, capture quiescence, a transposition table, history ordering, and material/positional evaluation.

Run with Python 3.13 (standard library only):

    MAKEFUN_ENV_URL=http://localhost:8080 python3 main.py

The engine plays each game and exits when the environment reports `done`.
