# 64-Maze Blitz Solver

[![make.fun](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/badboy0771/64-maze-blitz-solver/rank.svg)](https://make.fun)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/badboy0771/64-maze-blitz-solver/reward.svg)](https://make.fun)

Fast Python 3.13 exact shortest-path solver for batches of grid mazes
([64-Maze Blitz: Fastest Python Solver Wins](https://make.fun)).

## How it works

`main.py` (stdlib only, no network) reads the single batch file in
`/input/*.in` and writes one answer per maze to `/output/<id>.out`:
the fewest 4-directional steps from `S` to `E`, or `-1` if unreachable.

Speed is the whole game here (0.75 s wall per hidden test, fastest CPU
time wins), so the solver is built for it:

- **Bidirectional BFS** — level by level, strictly alternating sides, so
  the first meeting found is a shortest path. One flat distance array
  holds both sides (`+depth+1` from `S`, `-(depth+1)` from `E`), which
  roughly halves the cells explored on open grids versus plain BFS.
- **Flat grid padded with walls** — neighbours are `u-1, u+1, u-W, u+W`
  with no bounds checks; neighbours unrolled, no tuple allocation.
- **Byte-level parsing** — one C-level `bytes.split()` over the whole
  input; rows copied into a `bytearray` with slice assignment; `S`/`E`
  found with C-level `bytes.find`.
- **Minimal startup** — only `os` is imported; plain lists as queues
  with head indexes and bound `append` methods.

## Local results (Python 3.12 laptop, wall incl. ~27 ms interpreter start)

| case | cells | time |
| --- | --- | --- |
| p1-practice (kit example) | ~212,000 | 56 ms |
| 17× open 120×120 | 244,800 | 74 ms |
| 17× dense-random 120×120 | 244,800 | 33 ms |
| 1× serpentine 120×120 | 14,400 | 37 ms |
| 17× pocket-unreachable 120×120 | 244,800 | 32 ms |

In-process solve time on the practice test: ~24 ms versus ~42 ms for
a plain `deque` BFS reference (~1.7× faster). Outputs match the kit's
reference `.out` files byte-for-byte, and are deterministic across runs.

## License

MIT — see [LICENSE](LICENSE).
