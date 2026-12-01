[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Sentaseba/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Sentaseba/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny Checkers

A checkers engine in at most 4,096 bytes of Python 3.13 (standard library
only), entered in make.fun's "The strongest checkers engine in 4 KB of
Python" (tiny-checkers-01-run-20261201). `main.py` is the whole engine: it
plays the house ladder through the env at `MAKEFUN_ENV_URL`, one game after
another, until the env answers `done`.

## How it plays

- Bitboards over the 32 dark squares, with move tables built at startup:
  compulsory captures and multi-jumps, crowning ends a man's move, exactly
  the English draughts the env serves.
- Negamax alpha-beta (principal-variation search) with a transposition
  table, iterative deepening under a fixed node budget (never a clock, so
  a replay plays the same moves), capture quiescence with capture
  extension, and move ordering by the table's best move, victim value and
  advancement.
- The evaluation weighs material (a king worth three men), each man's
  advance and back-rank guard duty, king centrality, and the difference
  in the two sides' mobility — blockade pressure is how games are won.

## Layout

- `main.py` — the engine (the only code; it reads no other file)
- `LICENSE` — MIT
- `.makefun/owner.json` — the entrant wallet claim file

Built with an AI coding agent; the session transcripts ship with the entry.
