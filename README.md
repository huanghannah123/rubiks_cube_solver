# A Comparative Analysis of Heuristic and Pattern Database Search Algorithms for Optimal Solving of the Rubik's Cube State Space

[Hannah Huang](https://huanghannah123.github.io/STEMportfolio/research.html), Friends Academy. LISEF category: Software Design. Presenting at LISEF and NYSSEF.

This project measures how much each step up in search strategy helps when solving the 2x2x2 Rubik's Cube (Pocket Cube) in Python. It compares breadth-first search (BFS), A*, IDA* guided by a pattern database, and Monte Carlo Tree Search (MCTS) on the same cube positions. The 2x2x2 is the pilot puzzle because it is small enough to find shortest solutions on a laptop. IDA* found the true distance of every test position, BFS confirmed those distances up to 5 moves, and A* matched all 178. The next step is the 3x3x3 cube.

## Research paper

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25607883.svg)](https://doi.org/10.5281/zenodo.25607883)

**[Read the paper (PDF, 5 pages)](paper/Huang_Rubiks_Cube_Search_2026.pdf)**, or see the [preprint on Zenodo](https://doi.org/10.5281/zenodo.25607883). It has not been peer reviewed.

<a href="paper/Huang_Rubiks_Cube_Search_2026.pdf"><img src="paper/first_page.png" alt="First page of the paper" width="480"></a>

Huang, H. (2026). *A Comparative Analysis of Heuristic and Pattern Database Search Algorithms for Optimal Solving of the Rubik's Cube State Space* (Version v1) [Preprint]. Zenodo. https://doi.org/10.5281/zenodo.25607883 (CC BY 4.0)

## Research question

Do more advanced search methods (BFS, then A* and IDA*, then pattern-database IDA*, then MCTS) solve the cube more efficiently? Efficiency is measured three ways: accuracy (how often a solver finds a solution, and whether it is the shortest one), run time, and memory use.

## Results

The benchmark tested 178 cube positions, 20 at each optimal distance from 1 to 9 moves (18 at distance 1, one for each of the 18 moves). Positions are grouped by their true optimal distance, which IDA* finds and BFS confirms up to distance 5. Grouping by scramble length would be misleading, because a 7-move scramble can be only 4 moves from solved.

| Optimal distance | Solver | Solved | Median time (solved runs) | Median peak memory |
|---|---|---|---|---|
| 5 moves | BFS | 20 of 20 | 0.51 s | 40 MB |
| 5 moves | A* | 20 of 20 | 0.0053 s | 0.56 MB |
| 5 moves | IDA* | 20 of 20 | 0.0020 s | 0.003 MB (2.7 KB) |
| 5 moves | MCTS, sticker heuristic | 12 of 20 | 1.34 s | 28 MB |
| 5 moves | MCTS, corner heuristic | 4 of 20 | 1.76 s | 16 MB |
| 9 moves | A* | 20 of 20 | 10.1 s | 927 MB |
| 9 moves | IDA* | 20 of 20 | 14.7 s | 0.005 MB (5.1 KB) |
| 9 moves | MCTS, either heuristic | 0 of 20 | (none solved) | 14 to 28 MB |

Findings so far:

1. IDA* solved all 178 positions, and every solution was optimal. BFS agreed with IDA* on the optimal length of every position it ran on (distances 1 to 5).
2. BFS also finds optimal solutions, but at distance 5 it already used 40 MB, while IDA* used under 3 KB of search memory (plus its 5.6 MB pattern database, built once). It was not run past distance 5 because its visited set grows into the millions of states.
3. The sticker-heuristic MCTS solved every position up to 3 moves and 19 of 20 at 4 moves, then dropped to 12 of 20 at 5 moves, 3 of 20 at 6, and none from 7 to 9 within a 5-second budget. The corner-heuristic MCTS did worse from 4 moves on (18, 4, and 1 of 20 at distances 4 to 6). When it did solve a position, its solutions averaged up to 5 moves longer than optimal.
4. A* used the same pattern database as IDA* and also solved all 178 positions with optimal solutions. It never searches a state twice, so on the hardest (9-move) positions it generated fewer states than IDA* (median 3.7 million against 6.2 million) and finished faster (median 10.1 s against 14.7 s; slowest 12.7 s against 118 s). The cost is memory: A* keeps every state it reaches, so its peak memory grew to 927 MB at distance 9, while IDA* stayed near 5 KB. A* was added after the main run with `--add-astar`, on the same 178 positions and the same laptop.
5. Heuristic quality drives IDA*'s speed. The corner-permutation pattern database ignores orientation, so it underestimates more as positions get harder (graph 6), and IDA*'s work grows quickly after distance 7. Adding a second pattern database for corner orientation and taking the larger of the two values cut the search for the sample scramble `R U R2 F D F2 U` from 3,126 nodes to 70 nodes, with the same 6-move optimal solution.

All six graphs, the summary table, and the raw CSV data are in [`cube_solver/isef_results/`](cube_solver/isef_results/). The run used my laptop (Asus Zenbook 14, AMD Ryzen 7, Windows); the processor and Python version are listed at the top of `summary.txt`.

![Benchmark results](cube_solver/isef_results/all_figures.png)

### Earlier pilot run with A* (24 scrambles)

Before A* joined the 178-position benchmark, a separate run tested all four solvers on the same 24 scrambles (3 at each scramble length from 1 to 8, seed 2026), on the same laptop. Memory is the Python `tracemalloc` peak, without the pattern database.

| Solver | Solved | Shortest path | Median states | Slowest solve | Peak memory |
|---|---|---|---|---|---|
| BFS | 23 of 24 | 23 of 24 | 21,533 | 9.74 s | 540 MB |
| A* | 24 of 24 | 24 of 24 | 144 | 0.06 s | 5.8 MB |
| IDA* | 24 of 24 | 24 of 24 | 42 | 0.08 s | 0.003 MB |
| MCTS | 17 of 24 | 12 of 24 | 120,232 | 5.00 s | 23 MB |

BFS missed one scramble because it was capped at 3,000,000 states. MCTS ran out its 5-second limit on 7 scrambles without finding a solution. The script for this run is [`cube_solver/four_solver_benchmark.py`](cube_solver/four_solver_benchmark.py). Its output, including the machine it ran on, is in [`cube_solver/four_solver_results/`](cube_solver/four_solver_results/).

## Repository layout

| Path | Contents |
|---|---|
| `isef_rubiks_cube.py` | The whole benchmark project in one file (cube model, IDA*, A*, both MCTS versions, BFS, benchmark, graphs). Runs by itself. |
| `cube_solver/rubiks_cube_analysis.py` | 24-sticker cube model, the corner-permutation pattern database (BFS over all 40,320 corner permutations), and the IDA* solver. |
| `cube_solver/rubiks_cube_mcts.py` | MCTS with UCT selection and random rollouts, sticker-count rollout heuristic. |
| `cube_solver/rubiks_cube_mcts_improved_heuristic.py` | The same MCTS with a corner-aware rollout heuristic. |
| `cube_solver/four_solver_benchmark.py` | Head-to-head of BFS, A*, IDA*, and MCTS on the same 24 scrambles (3 at each scramble length 1 to 8). |
| `cube_solver/isef_benchmark.py` | Benchmark of BFS, A*, IDA*, and both MCTS versions; writes CSV files and six graphs. `--add-astar` adds A* to a finished run. |
| `cube_solver/isef_results/` | Benchmark output: `summary.txt`, `summary.csv`, `cases.csv`, `memory.csv`, and the graphs. |
| `standalone_solvers/cube2x2_bfs.py` | A `Cube` class (corner permutation and orientation) and a BFS solver with tests. |
| `standalone_solvers/cube2x2_ida.py` | IDA* with two pattern databases (corner permutation and corner orientation) combined with `max`. |
| `graph_search_basics/` | BFS, DFS, and A* on small graphs and a grid: the starting point before the cube. The BFS and DFS examples are adapted from GeeksforGeeks (credited in the files). |
| `docs/research_sources.md` | Annotated bibliography. |
| `paper/` | The research paper as a PDF. |
| `docs/research_plan.md` | Research Plan with its addendum (copy of the LISEF Google Doc). |
| `docs/research_design_table.md` | Research Design Table: hypothesis, variables, constants, and groups. |
| `docs/timeline.md` | Project timeline from the first BFS lesson to the LISEF upload deadline. |
| `docs/presentation_script.md` | Speaker notes from the 12-slide judging deck: five-minute script and judge questions, matched to the 178-position results. |

## How to run

Python 3.8 or newer.

```bash
pip install -r requirements.txt

# All-in-one file
python isef_rubiks_cube.py --demo      # solve one cube with IDA*, under a second
python isef_rubiks_cube.py --quick     # small benchmark, about 2 minutes
python isef_rubiks_cube.py             # full benchmark, about 45 minutes
python isef_rubiks_cube.py --add-astar # add A* to a finished run, about 6 to 10 minutes
python isef_rubiks_cube.py --replot    # redraw graphs from a finished run

# Same benchmark from the separate modules
cd cube_solver
python isef_benchmark.py --quick
python rubiks_cube_analysis.py         # IDA* example solve and pattern database plots

# Standalone solvers (standard library only)
python standalone_solvers/cube2x2_bfs.py
python standalone_solvers/cube2x2_ida.py
```

## Method

- Cube model: 24 stickers (8 corners, 3 stickers each) and 18 moves (each of the 6 faces turned clockwise, counterclockwise, or 180 degrees).
- IDA* uses an admissible heuristic (it never overestimates the remaining moves), so its first solution is always a shortest one. Move pruning skips turning the same face twice in a row and keeps only one order for opposite faces, which commute.
- MCTS uses UCT with exploration constant sqrt(2), random rollouts of 20 moves, and a budget of 5 seconds or 50,000 iterations per position.
- Statistics: success rates carry 95% Wilson confidence intervals. Runtime is reported for solved runs only, because a failed MCTS run always lasts its full time limit. Search work is counted as cube states generated, including MCTS rollout states. Peak memory is measured with Python's `tracemalloc` in a separate, untimed rerun of the identical search.
- Every random choice is seeded (seed 2026), so the benchmark is reproducible.

Limitations: The benchmark accepts one solved orientation, so a solved cube that has been turned as a whole does not count. This model has 88,179,840 positions, 24 times the usual 3,674,160, and 36 of the 178 test positions are closer to solved if whole-cube rotation is ignored. The full map of 3,674,160 positions comes from a separate 8-corner model and was not used to grade the 178 positions. Each timing was run once, and no significance tests were run. IDA* has no time limit, and 24 of its 178 solves took longer than the 5 seconds MCTS received (the slowest took 118 seconds). On failed positions both MCTS versions usually ran the full 5 seconds, but the sticker version reached a median of about 44,000 iterations and the slower corner version about 25,000, so the two MCTS versions did not search equal amounts. `tracemalloc` does not count Python's recursion stack, so IDA*'s search memory reads slightly low.

## Roadmap

- [x] BFS solver and full state-space map (3,674,160 positions, God's number 11 in the half-turn metric)
- [x] IDA* with pattern-database heuristics
- [x] MCTS with two rollout heuristics
- [x] Benchmark of BFS, IDA*, and MCTS grouped by optimal distance, with confidence intervals and memory
- [x] A* with a priority queue, compared head to head with BFS, IDA*, and MCTS (24 scrambles)
- [x] Upload the A* solver and the head-to-head script to this repository
- [x] A* added to the 178-position benchmark (all 178 solved optimally)
- [x] Retime A* on the same laptop as the other solvers
- [ ] Combined permutation and orientation pattern database in the main benchmark
- [ ] Weighted A* (f = 0.5g + h) as an extra comparison
- [ ] Extend to the 3x3x3 cube (started December 2026 with DeepCubeA's pretrained network in weighted A*; 19 of 20 test positions solved at the shortest length, and one stopped at the 600-second limit; that code and data are not in this repository yet)

## AI use

An AI assistant helped write and debug code, build graphs, and edit written work. The prompt log is part of my LISEF and NYSSEF paperwork. The DeepCubeA code and pretrained network used for the 3x3x3 extension were written by Agostinelli et al.

The research plan and timeline name some files that are not in this repository: `cube_simulator.py`, `ida_simulator.py`, `mcts_improved.py`, `compare_idastar_mcts.py`, and `compare_mcts_heuristics.py`.

## Key sources

The full annotated list is in [`docs/research_sources.md`](docs/research_sources.md). The core references are Hart, Nilsson, and Raphael (1968) for A*; Korf (1985) for IDA*; Culberson and Schaeffer (1998) and Korf (1997) for pattern databases; Kocsis and Szepesvari (2006) and Browne et al. (2012) for Monte Carlo Tree Search; and Agostinelli et al. (2019) for DeepCubeA, the learned heuristic used to start the 3x3x3 extension.

