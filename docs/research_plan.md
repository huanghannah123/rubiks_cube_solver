# Research Plan

This is a copy of the Research Plan (with its addendum) submitted for LISEF. The Google Doc is the original; this copy was last synced on December 10, 2026.

Hannah Huang  
A Comparative Analysis of Heuristic and Pattern Database Search Algorithms for Optimal Solving of the Rubik's Cube State Space  
Category: Systems Design

## A. Rationale

The Rubik's Cube is a standard test problem in artificial intelligence. It has a huge number of positions, but each one is easy to describe exactly, and the goal is a single solved state. A computer solves the cube by search. It starts from the scrambled position and explores possible moves until it reaches the solved state. The simplest method, breadth-first search (BFS), checks every position one move away, then two moves away, and so on. This always finds the shortest path, but the number of positions grows very fast with each move.

Researchers have built smarter methods to reduce that work. A\* (Hart, Nilsson, and Raphael, 1968\) uses a heuristic, an estimate of how many moves are left, to explore the most promising positions first. IDA\* (Korf, 1985\) keeps the same guarantee while using very little memory. Pattern databases (Culberson and Schaeffer, 1998\) are precomputed tables that give much better estimates, and Korf (1997) used them to find the first optimal solutions to random 3x3x3 cubes. More recent work uses Monte Carlo tree search (Kocsis and Szepesvari, 2006\) and reinforcement learning (Agostinelli et al., 2019), which sample or learn their way to a solution instead of relying on a hand-built table.

Most published work studies one method at a time, often on the 3x3x3, where the true shortest path for most positions is unknown. The 2x2x2 cube has only 3,674,160 positions (Scherphuis, n.d.). That is small enough for BFS to map every position and record its exact distance from solved, so every other method's result can be checked against the true shortest path. This project will use the 2x2x2 as a test bed to compare search methods on the same cubes, the same computer, and the same rules, before extending to the 3x3x3.

## B. Research question, hypothesis, engineering goal, and expected outcomes

### Research question

Across BFS, A\*, IDA\*, pattern-database IDA\*, and Monte Carlo tree search (MCTS), do the more complex algorithms solve the 2x2x2 cube more efficiently than basic search, measured by accuracy, run time, and memory use?

### Hypothesis

If more complex search algorithms (A\*, IDA\*, pattern-database IDA\*, and MCTS) are used to solve the 2x2x2 Rubik's Cube, then they will find the shortest path while exploring fewer states, running faster, and using less memory than BFS.

### Engineering goal

Build working 2x2x2 solvers in Python for all five methods, plus a benchmark program that runs every solver on the same test cubes and records whether each cube was solved, the solution length, search work, run time, and peak memory.

### Expected outcomes

BFS will solve every cube optimally, but it will explore the most positions and use the most memory.  
A\* will find optimal solutions with far fewer nodes than BFS. Its memory will still grow on hard cubes, because it stores every position waiting to be explored.  
IDA\* with the corner-position pattern database will find optimal solutions while using very little memory, and adding the corner-orientation table will cut its node count further.  
MCTS will find the shortest path while using less memory than BFS, because it grows its search tree only toward the most promising moves.

## C. Methods

### List of materials

Laptop computer: Asus Zenbook 14, Ryzen 7 8000-series processor with AMD Radeon graphics. The same machine will be used for every test.  
Python 3, used for all solvers, simulators, and benchmarks.  
Visual Studio Code with the Python extension, for writing, running, and debugging code and viewing graphs.  
Python standard library: collections.deque (BFS queue), heapq (A\* priority queue), random (seeded scrambles and MCTS rollouts), time (run time), tracemalloc (peak memory), csv (saving results), bytearray (the visited list for the full state-space map), and tkinter (visual simulators).  
NumPy: the 3D rotation math that generates the cube moves, and arrays for the plots.  
Matplotlib: the graphs.  
GitHub repository (github.com/huanghannah123/rubiks\_cube\_solver): stores and versions all code.  
Physical 2x2x2 and 3x3x3 Rubik's Cubes, for hand-checking scrambles and solutions.  
Published 2x2x2 distance table (Scherphuis, Jaap's Puzzle Page), an outside check on the BFS map.

### Procedures and methodology

All steps below will be done by the student. The mentor, Vadim Smolyakov, will review the code, test results, data analysis, and written work at the points marked "Mentor review." All data will come from the student's own programs. The only outside data will be the published 2x2x2 distance table, used only to check the BFS results.

#### Part 1: Setup

Install Python, NumPy, and Matplotlib on the laptop. Record the laptop model, processor, RAM, operating system, and Python version.  
Store all code in the GitHub repository. Record the commit ID so the exact code version used for data collection is known.

#### Part 2: Build and verify the cube model

3\. Build a 24-sticker model of the 2x2x2 that stores which sticker sits in each of the 24 sticker slots (8 corners, 3 stickers each). Generate all 18 moves (U, D, L, R, F, and B, each as a clockwise quarter turn, a counterclockwise quarter turn, and a half turn) by rotating each sticker's 3D position 90 degrees around its face's axis.  
4\. Write automated tests. Every quarter turn applied 4 times must return to solved, every move followed by its inverse must return to solved, every move must be a valid rearrangement of the stickers, (R U R' U') repeated 6 times must return to solved, and every scramble followed by its inverse must return to solved.  
5\. Run BFS from the solved cube over the whole state space, storing each position as one integer from 0 to 3,674,159 with a bytearray as the visited list. Count the positions at each distance and compare the counts with the published table (1, 9, 54, 321, 1,847, 9,992, 50,136, 227,536, 870,072, 1,887,748, 623,800, and 2,644 for distances 0 through 11). If any count does not match, stop and fix the cube model before going on.

#### Part 3: Build the solvers

6\. BFS (control): search outward from the scrambled cube with no heuristic, keeping a visited list so no position is expanded twice.  
7\. Pattern databases: use BFS to build a table of exact move counts for corner positions only, ignoring twist (8\! \= 40,320 entries), and a second table for corner orientations only. Each table solves an easier version of the puzzle, so neither will overestimate the true distance.  
8\. A\*: a heapq priority queue ordered by f \= g \+ h, where g is the moves made so far and h comes from the corner-position pattern database.  
9\. IDA\*: depth-first search with a bound on f \= g \+ h that rises each round, using the corner-position pattern database. Prune redundant moves (no same face twice in a row, and only one order for opposite faces, which commute) and store only the current path.  
10\. Pattern-database IDA\*: the same IDA\* with h \= max(corner position, corner orientation).  
11\. MCTS: UCT selection with exploration constant square root of 2 and random rollouts of 20 moves, rewarding each rollout by how close it gets to solved.  
12\. Check that every pattern-database heuristic is admissible: for test cubes at every distance, h must be less than or equal to the true distance.  
13\. Run self-tests. BFS and both IDA\* versions must return solutions of the true shortest length.  
Mentor review: the mentor will check the code and the self-test results before data collection begins.

#### Part 4: Collect data

14\. Choose 550 test cubes, 50 random positions at each true distance from 1 to 11, from the BFS distance table, and save them to a file so every solver gets the same cubes.  
15\. Run every solver on all 550 cubes with a 10-second limit per solve. Repeat each solve 3 times and use the median run time. Run MCTS with 3 random seeds.  
16\. For each solve, record whether the cube was solved, the solution length, extra moves beyond the shortest path, nodes generated, run time, and peak memory. Each solver will re-apply its own solution to the scrambled cube to confirm it reaches the solved state, and a solution that does not solve the cube will count as a failure. Each result will be saved as one row in a CSV file, and every random choice will be seeded so the experiment can be repeated.  
Mentor review: the mentor will check the results and the data analysis.

#### Part 5: Extension

17\. Extend the solvers to the 3x3x3 by adding edge pieces and corner and edge pattern databases, following Korf (1997). BFS will run only on short scrambles, because the full 3x3x3 space (about 4.3 x 10^19 positions) is far too large to map.

### Risk and safety

This project uses only a computer and software. It involves no human participants, no vertebrate animals, no potentially hazardous biological agents, and no hazardous chemicals, activities, or devices. No personal information will be collected.

### Data analysis

Accuracy: for each solver, report the number of cubes solved and the number solved with the shortest path at each true distance, with 95% Wilson confidence intervals (Wilson, 1927).  
Efficiency: report median run time and median nodes generated, with the middle 50 percent of values, at each true distance. Run time will be reported for solved cubes only, because a failed run always lasts its full time limit. Medians will be used because a few hard cubes can pull the mean up.  
Memory: report median peak memory at each true distance, and the one-time size of each pattern database.  
Heuristic quality: report each pattern database's maximum and mean distance, and confirm that h never exceeds the true distance for any test cube.  
Graphs: a log-scale histogram of positions at each distance from solved, compared with the published table; a histogram of each pattern database's distances; and graphs of success rate, run time, extra moves, nodes generated, and peak memory against true distance for every solver.  
Statistics: every solver runs on the same cubes, so solvers will be compared with paired tests, the Wilcoxon signed-rank test for two solvers and the Friedman test for all solvers at once, with p \< 0.05 as the cutoff.  
Conclusion: the hypothesis will be supported if A\*, both IDA\* versions, and MCTS find the shortest path with fewer nodes, less time, and less memory than BFS.

## D. Acknowledgements

Vadim Smolyakov: mentor; reviewed code, test results, data analysis, and written work.  
Mrs. Rebecca Glavan: adult sponsor; oversaw deadlines and reviewed forms.  
AI use: Claude (Anthropic) helped write and debug code, build graphs, and edit written work. The AI prompt log is attached after Form 2A.  
DeepCubeA (Agostinelli et al., 2019): published code and pretrained 3x3x3 network used for the 3x3x3 extension. This code was not written by the student.

## E. Bibliography

Agostinelli, F., McAleer, S., Shmakov, A., & Baldi, P. (2019). Solving the Rubik's cube with deep reinforcement learning and search. Nature Machine Intelligence, 1, 356-363. https\://doi.org/10.1038/s42256-019-0070-z  
Browne, C. B., Powley, E., Whitehouse, D., Lucas, S. M., Cowling, P. I., Rohlfshagen, P., Tavener, S., Perez, D., Samothrakis, S., & Colton, S. (2012). A survey of Monte Carlo tree search methods. IEEE Transactions on Computational Intelligence and AI in Games, 4(1), 1-43. https\://doi.org/10.1109/TCIAIG.2012.2186810  
Culberson, J. C., & Schaeffer, J. (1998). Pattern databases. Computational Intelligence, 14(3), 318-334. https\://doi.org/10.1111/0824-7935.00065  
Felner, A., Korf, R. E., & Hanan, S. (2004). Additive pattern database heuristics. Journal of Artificial Intelligence Research, 22, 279-318. https\://doi.org/10.1613/jair.1480  
Hart, P. E., Nilsson, N. J., & Raphael, B. (1968). A formal basis for the heuristic determination of minimum cost paths. IEEE Transactions on Systems Science and Cybernetics, 4(2), 100-107. https\://doi.org/10.1109/TSSC.1968.300136  
Jabbari Arfaee, S., Zilles, S., & Holte, R. C. (2010). Bootstrap learning of heuristic functions. Proceedings of the Third Annual Symposium on Combinatorial Search (SoCS 2010).  
Kocsis, L., & Szepesvari, C. (2006). Bandit based Monte-Carlo planning. In Machine Learning: ECML 2006 (Lecture Notes in Computer Science, Vol. 4212, pp. 282-293). Springer. https\://doi.org/10.1007/11871842\_29  
Kociemba, H. (n.d.). The two-phase algorithm. https\://kociemba.org/math/twophase.htm  
Konen, W. (2023). Towards learning Rubik's Cube with n-tuple-based reinforcement learning (arXiv:2301.12167). arXiv. https\://arxiv.org/abs/2301.12167  
Korf, R. E. (1985). Depth-first iterative-deepening: An optimal admissible tree search. Artificial Intelligence, 27(1), 97-109. https\://doi.org/10.1016/0004-3702(85)90084-0  
Korf, R. E. (1997). Finding optimal solutions to Rubik's Cube using pattern databases. Proceedings of the Fourteenth National Conference on Artificial Intelligence (AAAI-97), 700-705.  
Korf, R. E. (2000). Recent progress in the design and analysis of admissible heuristic functions. Proceedings of the Seventeenth National Conference on Artificial Intelligence (AAAI-2000), 1165-1170.  
Kunkle, D., & Cooperman, G. (2007). Twenty-six moves suffice for Rubik's Cube. Proceedings of the 2007 International Symposium on Symbolic and Algebraic Computation (ISSAC '07), 235-242. https\://doi.org/10.1145/1277548.1277581  
McAleer, S., Agostinelli, F., Shmakov, A., & Baldi, P. (2018). Solving the Rubik's Cube without human knowledge (arXiv:1805.07470). arXiv. https\://arxiv.org/abs/1805.07470  
Poole, D. L., & Mackworth, A. K. (2023). Artificial intelligence: Foundations of computational agents (3rd ed.). Cambridge University Press. https\://artint.info/3e/html/ArtInt3e.Ch3.html  
Python Software Foundation. (n.d.). collections: Container datatypes; heapq: Heap queue algorithm. Python 3 documentation. https\://docs.python.org/3/library/collections.html  
Rokicki, T., Kociemba, H., Davidson, M., & Dethridge, J. (2013). The diameter of the Rubik's Cube group is twenty. SIAM Journal on Discrete Mathematics, 27(2), 1082-1105. https\://doi.org/10.1137/120867366  
Scherphuis, J. (n.d.). The 2x2x2 Pocket Cube. Jaap's Puzzle Page. https\://www\.jaapsch.net/puzzles/cube2.htm  
Silver, D., Schrittwieser, J., Simonyan, K., Antonoglou, I., Huang, A., Guez, A., Hubert, T., Baker, L., Lai, M., Bolton, A., Chen, Y., Lillicrap, T., Hui, F., Sifre, L., van den Driessche, G., Graepel, T., & Hassabis, D. (2017). Mastering the game of Go without human knowledge. Nature, 550, 354-359. https\://doi.org/10.1038/nature24270  
Sutton, R. S., & Barto, A. G. (2018). Reinforcement learning: An introduction (2nd ed.). MIT Press. http\://incompleteideas.net/book/the-book-2nd.html  
Wilson, E. B. (1927). Probable inference, the law of succession, and statistical inference. Journal of the American Statistical Association, 22(158), 209-212. https\://doi.org/10.1080/01621459.1927.10502953

## ADDENDUM: CHANGES FROM THE ORIGINAL RESEARCH PLAN

### Summary of changes

Building and verifying the solvers took longer than planned, so the project ran smaller pilot experiments before the full benchmark. The early experiments chose test cubes by scramble length. MCTS scored poorly with its sticker-based reward, so improved MCTS versions were added. Scramble length turned out to be a poor measure of difficulty, because a 7-move scramble can be only 4 moves from solved, so the main benchmark grouped cubes by their true distance from solved instead. Pattern-database IDA\* with corner orientation, Weighted A\*, the 550-cube benchmark with distances 10 and 11, repeated runs, and significance tests moved to the next phase of the project, along with the 3x3x3 extension. Reinforcement learning was dropped from the project. After the main benchmark, A\* was added to it, and the 3x3x3 extension started with DeepCubeA's published code and pretrained network instead of hand-built 3x3x3 pattern databases. After the main benchmark, A\* was added to it, and the 3x3x3 extension started with DeepCubeA's published code and pretrained network instead of hand-built 3x3x3 pattern databases.

### Changes to the cube model

Two cube models were used. The 24-sticker model (rubiks\_cube\_analysis.py) was built as planned, and IDA\*, A\*, MCTS, and the main benchmark used it. All six faces turn, so no corner is held fixed. An 8-corner model (cube2x2\_bfs.py and cube\_simulator.py) was added for the full state-space map. It stores each corner's position and twist (0, 1, or 2), and its BFS searches with the 9 U, R, and F moves, which keep the DBL corner fixed and give the standard 3,674,160-position state space. A simulator test checked the sticker colors against an independent 3D cube model on 300 random move sequences, and the benchmark checked that the separate cube files agreed on all 18 moves before it ran.

### Changes to the solvers

The corner-position pattern database was built as planned. Its maximum distance was 7 and its mean was 4.72. A\* and IDA\* were built as planned, both using the corner-position pattern database. The corner-orientation table was built in a second IDA\* version (cube2x2\_ida.py), which uses h \= max(corner position, corner orientation), but it was not added to the main benchmark.  
MCTS used UCT selection with an exploration constant of the square root of 2 and random rollouts of 20 moves that never turn the same face twice in a row. A rollout that reached the solved cube scored 1\. Otherwise it scored half the fraction of stickers in place at the end of the rollout, which is not admissible.  
Three improved MCTS versions were added. Corner-aware MCTS (rubiks\_cube\_mcts\_improved\_heuristic.py) scored a position as 40 percent corners in the right place, 30 percent stickers in place, and 30 percent fully solved corners. MCTS PDB (mcts\_improved.py) scored a position as 1 minus its pattern-database distance divided by 8 and rewarded each rollout by the closest position it reached. MCTS PDB \+ guided used the same score, picked the rollout move that most lowered the pattern-database distance 70 percent of the time, and cut wasted moves out of the solution it found.

### Experiments that were run

Experiments 6 and 7, the two used in the presentation, ran on the laptop listed in the materials, and their result files record the machine. Each solver re-applied its own solution to the scrambled cube to confirm it reached the solved state, results were saved as CSV rows, and every random choice was seeded.  
Experiment 1, state space: BFS ran from the solved cube over all 3,674,160 positions and recorded the count at each distance for comparison with the published table.  
Experiment 2, IDA\* benchmark (rubiks\_cube\_analysis.py): IDA\* (depth limit 11\) ran on 9 scrambles, one at each scramble length from 1 to 9 moves (seed 7). It recorded whether each was solved, the solution length, nodes expanded and generated, moves pruned, run time, the number of bound rounds, and the starting heuristic value, plus the nodes and time for each bound round on the example scramble R U R2 F D F2 U.  
Experiment 3, MCTS benchmark (rubiks\_cube\_mcts.py): MCTS ran on 25 scrambles, 5 at each scramble length of 1, 3, 5, 7, and 9 moves (seed 1234), with a limit of 5 seconds or 50,000 iterations per cube.  
Experiment 4, IDA\* vs MCTS (compare\_idastar\_mcts.py): IDA\* and MCTS ran on the same 15 scrambles, cycling through scramble lengths 1 to 7 (seed 1234), with MCTS limited to 2 seconds or 50,000 iterations.  
Experiment 5, improved MCTS (compare\_mcts\_heuristics.py): IDA\*, MCTS (sticker score), MCTS PDB, and MCTS PDB \+ guided ran on the same 35 scrambles, 5 at each scramble length from 1 to 7 (seed 1234), with MCTS limited to 5 seconds or 50,000 iterations.  
Experiment 6, head-to-head with A\* (four\_solver\_benchmark.py): BFS, A\*, IDA\*, and MCTS ran on the same 24 scrambles, 3 at each scramble length from 1 to 8 (seed 2026). A\* used the corner-position pattern database. BFS stopped and counted the cube as unsolved after 3,000,000 states, and MCTS stopped after 5 seconds or 50,000 iterations. Peak memory was measured with tracemalloc in a second, untimed run of each solve.  
Experiment 7, main benchmark grouped by true distance (isef\_benchmark.py, also packaged as isef\_rubiks\_cube.py): test cubes were found by scrambling a solved cube d to d \+ 2 moves and solving it with IDA\* capped at depth d, filing each cube under its true distance (seed 2026). Filling the bins took 3,781 scrambles. The benchmark ran BFS (distances 1 to 5 only, because its visited list grows into the millions beyond that), IDA\*, MCTS (sticker score), and corner-aware MCTS on 178 positions: 20 at each true distance from 2 to 9 and all 18 at distance 1 (one for each of the 18 moves). MCTS was limited to 5 seconds or 50,000 iterations, with rollouts of 20 moves. It recorded whether each cube was solved, the solution length, extra moves beyond the shortest path, run time, and cube states generated (for MCTS this includes every rollout state). BFS independently checked that every IDA\* solution up to distance 5 was the shortest path. Peak memory was measured with tracemalloc in a separate, untimed replay of the same search on 3 positions per distance, and the memory cost of building the pattern database was measured once. Before the full run, a smaller test run of the same program (28 positions, 4 at each true distance from 1 to 7, 2-second MCTS limit) checked that the code worked. A\* with the corner-position pattern database was later run on the same 178 saved positions with a separate option (--add-astar), so the other solvers did not have to be rerun.  
Experiment 8, 3x3x3 extension with DeepCubeA (Agostinelli et al., 2019): the published DeepCubeA code and its pretrained 3x3x3 network were run on the same laptop, with current versions of PyTorch and NumPy and the outdated NumPy calls updated. The network's distance estimate served as the heuristic for weighted A\* (weight 0.6, batch size 1000). The test set had 20 positions: 3 at each distance from 1 to 6, made from short scrambles, and 2 deep positions from DeepCubeA's published test set. It recorded the solution length, nodes generated, run time, and the network's starting estimate. The network was not trained or changed in this project.

### Changes to the data analysis

The early experiments (2 to 6\) had 1 to 5 cubes per scramble length, which is too few for significance tests, so their results are reported as counts and medians. Experiment 7 reports success rates with 95% Wilson confidence intervals at each true distance. With 18 to 20 cubes per distance, the intervals are still 16 to 39 percentage points wide, so the Wilcoxon and Friedman tests moved to the next phase, when every solver will run on the full 550-cube set.

### Next phase

Run the full 550-cube benchmark (50 positions at each true distance from 1 to 11\) with a 10-second limit, 3 repeats, and 3 MCTS seeds, then compare solvers with the Wilcoxon and Friedman tests.  
Add the corner-orientation pattern database to A\* and IDA\* in the main benchmark, and add Weighted A\* (f \= 0.5g \+ h) as an extra comparison.  
Make guided MCTS keep searching after its first solution so it returns shorter paths.  
Run DeepCubeA on more deep 3x3x3 test positions and, if time allows, compare it with IDA\* using corner and edge pattern databases (Korf, 1997).
