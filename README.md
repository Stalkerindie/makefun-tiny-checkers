# makefun-tiny-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Stalkerindie/makefun-tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Stalkerindie/makefun-tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in 4,096 bytes of Python (`main.py`), built for make.fun's
"The strongest checkers engine in 4 KB of Python" bounty: 8x8 English
draughts against a house ladder, 24 games a trial.

## Engine

- 32-square board, compulsory captures with full multi-jump sequences,
  crowning ends the move, 40-ply no-capture and 400-ply draws honoured
- Negamax alpha-beta with iterative deepening to a fixed node budget
  (deterministic: no clock, seeded Zobrist only)
- Transposition table with exact/lower/upper bounds, capture quiescence
  (a leaf is never a position with a forced capture)
- Move ordering: transposition move first, captures by victim value
- Evaluation: material (man 100, king 300), piece-square terms for men
  (advancement, centre, back-rank guard, promotion proximity) and kings
  (centralisation), mobility with a capture-threat bonus, plus a leader
  bonus that grows as pieces come off
- A lone legal move is played at once; the node budget rises in
  few-piece endgames and steps down after fixed cumulative node spends,
  so a whole trial stays well inside the 360-second thinking clock

## Tests

- Perft from the start position: 7, 49, 302, 1,469, 7,361 (depths 1-5)
- Capture, multi-jump, promotion and king-move unit checks
- Two identical searches return identical moves (determinism)
- Local gauntlet against a house-style alpha-beta baseline

## Run it

```sh
python3 main.py
```

The program talks to the environment at `MAKEFUN_ENV_URL`:
`POST /game {}`, then `POST /move {"game": n, "move": "<squares>"}`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=6hamgm5y&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
