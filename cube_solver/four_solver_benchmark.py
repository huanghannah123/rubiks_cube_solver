"""
Four-solver benchmark for the 2x2x2 Rubik's Cube (ISEF).

Runs BFS, A*, IDA*, and MCTS on the SAME scrambles and records, for each solve:
solved, solution length, optimal (matches the true shortest length), nodes,
run time, and peak memory.

Uses these files from the same folder:
    rubiks_cube_analysis.py   cube, moves, corner pattern database, IDA*
    rubiks_cube_mcts.py       Monte Carlo tree search solver

Run:
    python four_solver_benchmark.py

Output (folder four_solver_results/):
    four_solver_results.csv   one row per (cube, solver)
    four_solver_summary.csv   one row per solver
    four_solver_summary.txt   the machine and settings, plus the summary table
    four_solver_plots.png     percent solved, nodes, time, memory by scramble length

Test cubes: 24 scrambles, 3 at each scramble length from 1 to 8 moves (seed 2026).

How memory is measured
----------------------
Each solve runs twice. Run 1 measures time with nothing else running.
Run 2 measures peak memory with Python's tracemalloc (tracemalloc slows code
down, so its time is not used). MCTS stops on a time limit, so in run 2 it is
given exactly the number of iterations it used in run 1, which makes it build
the same tree.
"""

import contextlib
import csv
import heapq
import io
import platform
import random
import statistics
import time
import tracemalloc
from collections import deque
from pathlib import Path

with contextlib.redirect_stdout(io.StringIO()):       # hide startup prints
    import rubiks_cube_analysis as rca
    import rubiks_cube_mcts as rcm

OUT = Path(__file__).resolve().parent / "four_solver_results"
SOLVERS = ["BFS", "A*", "IDA*", "MCTS"]
MCTS_TIME_LIMIT = 5.0          # same limit as the main benchmark
MCTS_ITERATIONS = 50_000
BFS_NODE_LIMIT = 3_000_000     # BFS gives up past this many generated states
SEED = 2026


# ---------------------------------------------------------------- solvers
def solve_bfs(start):
    """Plain breadth-first search on the 24-sticker state. No heuristic."""
    if start == rca.SOLVED:
        return [], 0
    parent = {start: None}                 # state -> (previous state, move)
    frontier = deque([(start, None)])
    generated = 0
    while frontier:
        state, last_face = frontier.popleft()
        for name, perm, face in rca.ACTIONS:
            if rca.should_prune(last_face, face):
                continue
            nxt = rca.apply_move(state, perm)
            generated += 1
            if nxt in parent:
                continue
            parent[nxt] = (state, name)
            if nxt == rca.SOLVED:
                path = []
                while parent[nxt] is not None:
                    nxt, move = parent[nxt]
                    path.append(move)
                return path[::-1], generated
            if generated > BFS_NODE_LIMIT:
                return None, generated
            frontier.append((nxt, face))
    return None, generated


def solve_astar(start):
    """A*: always expand the state with the lowest f = g + h.
    h = the corner-permutation pattern database (rca.heuristic)."""
    if start == rca.SOLVED:
        return [], 0
    g = {start: 0}
    parent = {start: None}
    tie = 0
    heap = [(rca.heuristic(start), 0, tie, start, None)]
    closed = set()
    generated = 0
    while heap:
        f, gs, _, state, last_face = heapq.heappop(heap)
        if state in closed:
            continue
        if state == rca.SOLVED:
            path = []
            while parent[state] is not None:
                state, move = parent[state]
                path.append(move)
            return path[::-1], generated
        closed.add(state)
        for name, perm, face in rca.ACTIONS:
            if rca.should_prune(last_face, face):
                continue
            nxt = rca.apply_move(state, perm)
            generated += 1
            ng = gs + 1
            if nxt in closed or ng >= g.get(nxt, 99):
                continue
            g[nxt] = ng
            parent[nxt] = (state, name)
            tie += 1
            heapq.heappush(heap, (ng + rca.heuristic(nxt), ng, tie, nxt, face))
    return None, generated


def solve_ida(start):
    solver = rca.IDAStarSolver()
    path = solver.solve(start, max_depth=11, verbose=False)
    return path, solver.generated


def solve_mcts(start, seed, iterations, time_limit):
    solver = rcm.MCTSCubeSolver(solved=rca.SOLVED, actions=rca.ACTIONS,
                                apply_move=rca.apply_move, seed=seed,
                                history_interval=0)
    path = solver.solve(start, iterations=iterations, time_limit=time_limit)
    st = solver.stats
    return path, st["expanded_nodes"] + st["rollout_steps"], st["iterations"]


def run(name, start, seed, mcts_iterations=None):
    """Returns (path, nodes, mcts_iterations_used)."""
    if name == "BFS":
        return (*solve_bfs(start), None)
    if name == "A*":
        return (*solve_astar(start), None)
    if name == "IDA*":
        return (*solve_ida(start), None)
    if mcts_iterations is None:
        return solve_mcts(start, seed, MCTS_ITERATIONS, MCTS_TIME_LIMIT)
    return solve_mcts(start, seed, mcts_iterations, 10_000)


# -------------------------------------------------------------- benchmark
def make_cases(lengths, per_length, seed):
    rng = random.Random(seed)
    cases = []
    for length in lengths:
        for _ in range(per_length):
            scramble = rca.make_random_scramble(length, rng)
            cases.append((length, scramble, rca.scramble_cube(scramble)))
    return cases


def benchmark(lengths=range(1, 9), per_length=3, seed=SEED):
    OUT.mkdir(exist_ok=True)
    cases = make_cases(lengths, per_length, seed)
    rows = []
    for cid, (length, scramble, start) in enumerate(cases, 1):
        results = {}
        for name in SOLVERS:
            t0 = time.perf_counter()
            path, nodes, iters = run(name, start, seed + cid)
            seconds = time.perf_counter() - t0

            tracemalloc.start()
            run(name, start, seed + cid, mcts_iterations=iters)
            peak_mb = tracemalloc.get_traced_memory()[1] / 1e6
            tracemalloc.stop()

            ok = path is not None and rca.apply_solution(start, path) == rca.SOLVED
            results[name] = dict(path=path if ok else None, nodes=nodes,
                                 seconds=seconds, peak_mb=peak_mb, iters=iters)
        # BFS and IDA* are both optimal; use them to get the true shortest length
        optimal_len = min(len(r["path"]) for n, r in results.items()
                          if n in ("BFS", "IDA*") and r["path"] is not None)
        for name, r in results.items():
            solved = r["path"] is not None
            rows.append({
                "case_id": cid, "scramble_length": length, "scramble": scramble,
                "true_distance": optimal_len, "solver": name, "solved": solved,
                "solution_length": len(r["path"]) if solved else "",
                "optimal": solved and len(r["path"]) == optimal_len,
                "nodes": r["nodes"], "seconds": round(r["seconds"], 6),
                "peak_memory_mb": round(r["peak_mb"], 3),
                "mcts_iterations": r["iters"] if r["iters"] is not None else "",
                "solution": " ".join(r["path"]) if solved else "",
            })
        line = ", ".join(f"{n} {'ok' if results[n]['path'] is not None else 'FAIL'}"
                         for n in SOLVERS)
        print(f"cube {cid}/{len(cases)}  scramble {length}  shortest {optimal_len}:  {line}",
              flush=True)

    with open(OUT / "four_solver_results.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    return rows


def summarize(rows):
    table = []
    for name in SOLVERS:
        r = [x for x in rows if x["solver"] == name]
        solved = [x for x in r if x["solved"]]
        table.append({
            "solver": name,
            "cubes": len(r),
            "solved": len(solved),
            "optimal": sum(x["optimal"] for x in r),
            "median_nodes": int(statistics.median(x["nodes"] for x in r)),
            "max_nodes": max(x["nodes"] for x in r),
            "median_seconds": round(statistics.median(x["seconds"] for x in r), 4),
            "max_seconds": round(max(x["seconds"] for x in r), 3),
            "median_peak_memory_mb": round(statistics.median(x["peak_memory_mb"] for x in r), 4),
            "max_peak_memory_mb": round(max(x["peak_memory_mb"] for x in r), 3),
        })
    with open(OUT / "four_solver_summary.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(table[0]))
        w.writeheader()
        w.writerows(table)

    machine = (f"{platform.processor() or platform.machine()}, {platform.system()}, "
               f"Python {platform.python_version()}")
    lines = [
        "2x2x2 Rubik's Cube: BFS, A*, IDA*, and MCTS on the same scrambles",
        f"Machine: {machine}",
        f"Cubes: 24 scrambles, 3 at each scramble length 1-8 (seed {SEED})",
        f"BFS stops after {BFS_NODE_LIMIT:,} generated states. "
        f"MCTS budget: {MCTS_TIME_LIMIT:g} s or {MCTS_ITERATIONS:,} iterations.",
        "Memory: tracemalloc peak during the search; the pattern database is not counted.",
        "",
        f"{'solver':<6}{'solved':>8}{'optimal':>9}{'median nodes':>14}"
        f"{'slowest s':>11}{'peak MB':>10}",
    ]
    for t in table:
        lines.append(f"{t['solver']:<6}{t['solved']:>5}/{t['cubes']:<2}{t['optimal']:>6}/{t['cubes']:<2}"
                     f"{t['median_nodes']:>14,}{t['max_seconds']:>11}{t['max_peak_memory_mb']:>10}")
    mcts_fail = [x for x in rows if x["solver"] == "MCTS" and not x["solved"]]
    if mcts_fail:
        capped = sum(1 for x in mcts_fail if x["mcts_iterations"] == MCTS_ITERATIONS)
        lines.append(f"\nMCTS failures: {len(mcts_fail)} "
                     f"({capped} used all {MCTS_ITERATIONS:,} iterations, "
                     f"{len(mcts_fail) - capped} ran out the {MCTS_TIME_LIMIT:g} s limit)")
    text = "\n".join(lines) + "\n"
    (OUT / "four_solver_summary.txt").write_text(text, encoding="utf-8")
    print(text)
    return table


def plot(rows):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    colors = {"BFS": "#6b7280", "A*": "#2563eb", "IDA*": "#b91c1c", "MCTS": "#7c3aed"}
    markers = {"BFS": "s", "A*": "o", "IDA*": "D", "MCTS": "P"}
    lengths = sorted({x["scramble_length"] for x in rows})
    panels = [("solved", "Percent of cubes solved", "%", False),
              ("nodes", "Nodes generated (median)", "nodes, log scale", True),
              ("seconds", "Run time (median)", "seconds, log scale", True),
              ("peak_memory_mb", "Peak memory (median)", "MB, log scale", True)]
    fig, axes = plt.subplots(2, 2, figsize=(12, 8.5))
    for ax, (key, title, ylabel, log) in zip(axes.flat, panels):
        for name in SOLVERS:
            ys = []
            for L in lengths:
                grp = [x for x in rows if x["solver"] == name and x["scramble_length"] == L]
                if key == "solved":
                    ys.append(100 * sum(x["solved"] for x in grp) / len(grp))
                else:
                    ys.append(max(statistics.median(x[key] for x in grp), 1e-4))
            ax.plot(lengths, ys, marker=markers[name], color=colors[name],
                    label=name, linewidth=2)
        if log:
            ax.set_yscale("log")
        else:
            ax.set_ylim(-5, 105)
        ax.set_title(title)
        ax.set_xlabel("Scramble length (moves)")
        ax.set_ylabel(ylabel)
        ax.set_xticks(lengths)
        ax.grid(True, alpha=0.3)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
    axes[0, 0].legend()
    fig.suptitle("2x2x2 Rubik's Cube: four solvers on the same scrambles")
    fig.tight_layout()
    fig.savefig(OUT / "four_solver_plots.png", dpi=180, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    rows = benchmark()
    summarize(rows)
    plot(rows)
    print(f"Saved in {OUT}")
