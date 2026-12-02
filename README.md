# Tiny Checkers Engine

![Competition](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)
![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/mytlyy2026/makefun-checkers/rank.svg)
![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/mytlyy2026/makefun-checkers/reward.svg)

An 8x8 English draughts engine in a single `main.py` of at most 4,096 bytes,
written for the [make.fun tiny-checkers competition](https://make.fun/c/tiny-checkers-01-run-20261201).

## How it plays

- Full move generation on the 32 dark squares: compulsory captures,
  multi-jumps, crowning ends the move.
- Negamax alpha-beta search with a transposition table, PVS, iterative
  deepening under a fixed node budget (never a clock, so replays match),
  and capture extensions so a leaf is never a position with a capture due.
- Evaluation: material (man 100, king 200), piece-square terms for men
  (advancement, centre, back-rank guard) and kings (centralisation), plus
  an endgame term that amplifies a material lead as pieces come off.
- The root move is always chosen from the env's own `legal_moves`.

## Running

The engine talks to the contest env at `MAKEFUN_ENV_URL`
(`POST /game`, `POST /move`) and plays the whole gauntlet, one game
after another, until the env answers `{"status": "done"}`.

    MAKEFUN_ENV_URL=http://store:8080 python3 -P -s main.py

Python 3.13, standard library only. MIT licensed (see `LICENSE`).
