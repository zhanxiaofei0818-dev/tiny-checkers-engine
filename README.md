# TinyCheckers — a checkers engine in 4 KB of Python

[![make.fun bounty](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/zhanxiaofei0818-dev/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/zhanxiaofei0818-dev/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

An English draughts (8×8 checkers) engine written for make.fun's
[“The strongest checkers engine in 4 KB of Python”](https://make.fun/bounty/tiny-checkers-01-run-20261201)
bounty. `main.py` is the whole engine: at most 4,096 bytes as committed,
Python 3 standard library only, golfed by hand into plain readable-ish
source (no packing) from a longer readable implementation.

## How it plays

- Bitboard position (three 32-bit masks) with table-driven move
  generation: compulsory captures, multi-jumps, crowning ends the move.
- Negamax alpha-beta search with a transposition table, capture-first
  move ordering and capture quiescence, deepened iteratively to a fixed
  node budget — never a clock and no randomness, so replays play the
  same moves.
- Evaluation: material, piece-square tables, mobility, back-rank
  guard, runaway men, king-endgame terms and a progress term for the
  40-quiet-ply draw rule.

## License

MIT — see `LICENSE`.
