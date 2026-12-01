# tiny-checkers-01

A checkers engine (8x8 English draughts) in at most 4,096 bytes of Python,
entered in make.fun's "The strongest checkers engine in 4 KB of Python"
bounty (tiny-checkers-01-run-20261201).

`main.py` is the whole engine: bitboard board, negamax alpha-beta with
iterative deepening (fixed node budget per move), transposition table,
killer + history move ordering, capture extensions, and a material +
piece-square evaluation. Python 3.13 standard library only; it reads no
other file and makes no model calls. Deterministic: fixed node budget,
no clock reads, no unseeded randomness.

Local practice trials (7 x 24 games vs the house ladder) averaged about
1280 Elo — around the house nodes-32k level, above depth-8.

## License

MIT. See LICENSE.
