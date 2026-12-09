# 64-Maze Blitz — Fastest Python Solver

[![make.fun](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/competitions/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

A fast exact shortest-path solver for the make.fun competition **64-Maze
Blitz: Fastest Python Solver Wins** — it reads a batch of up to 64 grid
mazes and writes the minimum 4-directional step count from `S` to `E` for
each, or `-1` when unreachable. Free to enter; the top 3 fastest solvers
share $2.00 USDC.

- `main.py` — the solver (Python 3.13, standard library only). Run it as
  `python3 main.py`; it reads the batch from `/input/<id>.in` and writes one
  answer line per maze to `/output/<id>.out`.

## How it works

Bidirectional breadth-first search, layer by layer, over a flat grid padded
with walls. Both searches expand one full layer at a time and the smaller
frontier goes first, so the work stays near the pockets around `S` and `E`
instead of flooding the whole grid. A layer that meets the other side
returns the smallest meeting distance found in that layer, which is exact:
any shorter path would have to cross an edge whose nearer endpoint is
discovered in that same layer with a smaller meeting distance. No diagonal
moves, no wrapping — the wall padding blocks both.

## Local results

Public examples (kit `examples/`), all byte-identical to the reference
outputs:

| case | mazes | result |
|---|---|---|
| ex1-brief | 2 | pass |
| ex2-edges | 15 | pass |
| p1-practice | 40 (~212,000 cells) | pass, ~0.05 s wall including Python start (cap 0.75 s) |

Differential-tested against a plain single-direction BFS on 3,000 random
mazes (open, dense-wall, corridor, pocket, tiny 2×2 up to 120×120):
0 mismatches. On a synthetic suite shaped like the hidden tests (mixed,
random-wall, open, serpentine-corridor, unreachable-pocket, single 120×120
maze) it runs ~3.4× faster than the plain BFS the kit rules describe as
the reference.
