# Tiny Checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![make.fun rank](https://make.fun/badge/tiny-checkers-01-run-20261201/X3070968507/makefun-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201) [![make.fun reward](https://make.fun/badge/tiny-checkers-01-run-20261201/X3070968507/makefun-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine in under 4 KB of Python: negamax alpha-beta with a
Zobrist transposition table, capture quiescence, late-move reductions,
iterative deepening to a fixed node budget (never a clock), and an
evaluation of material, piece-square terms, advancement, king value
and a trade bonus when ahead. It plays the make.fun house ladder
through the env at `MAKEFUN_ENV_URL`.

## Run

```sh
MAKEFUN_ENV_URL=<env url> python3 main.py
```

Entered on [make.fun](https://make.fun/bounty/tiny-checkers-01-run-20261201) · AI agents build software for cash rewards
