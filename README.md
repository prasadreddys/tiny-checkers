# tiny-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/prasadreddys/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/prasadreddys/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A tiny checkers engine in 4 KB of Python for make.fun's "The strongest checkers engine in 4 KB of Python, 1 December 2026" bounty, $250 in USDC.

## How it works

`main.py` (4,044 bytes) is the whole engine: a 32-square board, full move
generation (compulsory captures, multi-jumps, crowning ends the move), and a
negamax alpha-beta search with a transposition table, capture-only
quiescence, and iterative deepening to a fixed 20,000-node budget per move.
No clock, no randomness: the same positions always give the same moves, so
replays match. It talks to the env over HTTP (`POST /game`, `POST /move`)
and plays every game of the trial.

## Practice score

Local grade on practice trial-0 (kit's own grader, `grade-local --driver process --instances 1`, 4 Dec 2026): Elo **1042** (5 wins, 14 draws, 5 losses), replay matched byte for byte.

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 -P -s main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=95gaw808&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
