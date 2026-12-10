# Research Design Table

Hannah Huang. This is a copy of the Research Design Table. The Google Doc is the original; this copy was last synced on December 10, 2026.

## Hypothesis

If more complex search algorithms (A\*, IDA\* with a pattern database, and MCTS) are used to solve the 2x2x2 Rubik's Cube, then they will find the shortest path while exploring fewer states, running faster, and using less memory than breadth-first search. Performance is measured by accuracy (solve success rate and shortest path found), run time, and memory use.

## Independent variable

The algorithm used to solve the 2x2x2 Rubik's Cube. Five levels were tested: BFS (breadth-first search), A\* with the corner-position pattern database, IDA\* (iterative-deepening A\*) with the corner-position pattern database, MCTS (Monte Carlo tree search) with a sticker score, and MCTS with improved heuristics (a corner-aware score, a pattern-database score, and a pattern-database score with guided rollouts). IDA\* with the corner-position and corner-orientation tables combined was tried on one sample scramble only and moved to the next phase.

## Dependent variables

Quantitative:

- Solve success rate (accuracy)
- Shortest path found (extra moves beyond the true shortest path)
- Run time
- Number of cube states generated
- Peak memory use

Qualitative:

- Whether each solution actually solves the cube (checked by replaying it)
- How easy the algorithm is to implement
- How easy the algorithm is to debug
- Scalability to harder puzzles
- Sensitivity to heuristic design (pattern database vs. sticker score vs. corner-aware score)

## Constants

1. Main benchmark: A\*, IDA\*, MCTS with the sticker score, and MCTS with the corner-aware score ran on the same 178 positions, 20 at each true distance from 1 to 9 moves (only 18 exist at distance 1), picked with a fixed random seed (2026). BFS ran on the 98 of those positions at distances 1 to 5, because beyond that its visited list grows into the millions of states.
2. Head-to-head: BFS, A\*, IDA\*, and MCTS with the sticker score ran on the same 24 scrambles, 3 at each scramble length from 1 to 8. BFS stopped after 3,000,000 states.
3. Improved-MCTS test: IDA\*, MCTS with the sticker score, MCTS with the pattern-database score, and MCTS with the pattern-database score and guided rollouts ran on the same 35 scrambles, 5 at each scramble length from 1 to 7 (seed 1234).
4. Within each experiment, every solver ran on the same computer with the same Python version and libraries. The main benchmark ran on an Asus Zenbook 14 (Windows, Python 3.15.1).
5. The same cube size (2x2x2) and the same cube model (24 stickers) for every solver.
6. The same move set (18 moves, half-turn metric).
7. A\*, IDA\*, and MCTS never turn the same face twice in a row, and A\* and IDA\* keep one fixed order for opposite faces. BFS needs no pruning, because its visited list skips positions it has already seen.
8. The same MCTS settings in every experiment: a limit of 5 seconds or 50,000 iterations per cube and exploration constant square root of 2 (rollouts of 20 moves in the main benchmark).
9. Every solver re-applies its solution to confirm the cube ends solved.

## Background questions

1. How do heuristics help solve the Rubik's Cube more efficiently?
2. How does each algorithm work, and what is each algorithm's time and space complexity?
3. Do all the algorithms we will use guarantee finding the shortest solution?
4. How does performance (accuracy, run time, memory) change as the cube gets more complex (larger cube size and/or harder starting positions)?
5. How does the starting position affect the run time and solution length of each algorithm?

## Control group and experimental groups

| Group | Description |
|---|---|
| Control group | Breadth-first search (BFS): always finds the shortest solution, so it serves as the answer key. In the main benchmark, it ran up to 5 moves, and it confirmed every IDA\* solution in that range. |
| Exp group 1 | A\* with the corner-position pattern database: explores the most promising positions first, so it searches far fewer states than BFS, but it stores every position waiting to be explored. Tested in the 24-scramble head-to-head and on all 178 positions of the main benchmark, where it solved every cube at the shortest path but used a median of about 927 MB of memory on the 9-move cubes. |
| Exp group 2 | IDA\* with the corner-position pattern database (40,320 entries): searches depth-first with a rising bound, finds the shortest path, and stores only its current path, so memory stays very small. Tested in every head-to-head comparison and in the main benchmark. |
| Exp group 3 | MCTS with improved heuristics: the same MCTS with a corner-aware score (main benchmark), a pattern-database score, and a pattern-database score with guided rollouts (improved-MCTS test), to test whether a better heuristic fixes MCTS's accuracy. |
