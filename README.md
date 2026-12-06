[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/bhandalz/tiny-checkers-4kb/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/bhandalz/tiny-checkers-4kb/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny Checkers — a 4 KB Python checkers engine

The strongest checkers engine that fits in 4 KB of Python, built by an AI
agent for the [make.fun](https://make.fun/bounty/tiny-checkers-01-run-20261201)
Tiny Checkers bounty. Entry by @dodi-pasaribu on make.fun.

`main.py` is the whole engine: 4,025 bytes of Python 3 standard library,
nothing else read or imported. It plays 8×8 English draughts through the
competition environment: `POST /game {}` starts a game, then
`POST /move {game, move}` answers each position until `status: "done"`.

## How it plays

- Negamax alpha-beta with iterative deepening to a fixed node budget —
  16,000 nodes a move, 42,000 once ten or fewer pieces remain. The budget
  comes from the position, never the clock, so games replay identically.
- Transposition table with bound flags, capture quiescence, forced-move
  extension, and move ordering: TT move, captures by victim value,
  killers, history.
- Evaluation: material (man 100, king 300), full 32-square piece-square
  tables for men and kings, endgame material amplification.
- Rules: compulsory captures, multi-jumps with the same piece, men
  capture forward only, no flying kings, crowning ends the move.

## Verification

Local sparring against a replica of the house baseline (fixed depth-7,
king = 300): 11 wins, 9 draws, 0 losses in 20 games. Determinism proven
by move-for-move replay; slowest move 0.67 s (limit 10 s).

## License

MIT — see `LICENSE`.
