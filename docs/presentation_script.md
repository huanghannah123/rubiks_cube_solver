# Presentation script and judge questions

Speaker notes for the 5-minute virtual judging presentation (LISEF and NYSSEF), copied from the slide deck. Slides 1 to 8 are the main talk; slides 9 to 12 are backup slides for questions. Each question has a simple answer first and expert terms for a technical judge.

Numbers match the 178-position benchmark in [`cube_solver/isef_results`](../cube_solver/isef_results/summary.txt), with A* timed on the same laptop as the other solvers.

## Slide 1: Title slide

**Script.** Hi, I'm Hannah Huang, and I've competed in Rubik's Cube competitions since 2021. Solving a cube is a search problem, finding the shortest route from a scramble back to solved. Computers face the same problem in route planning and robotics, so I tested which search method handles it best.  

**Elevator pitch (30 seconds).**  
Hi, I'm Hannah Huang, and I've competed in Rubik's Cube competitions since 2021. My project asks which computer search method solves a cube most efficiently. I tested four solvers in Python on the same 178 positions of a two by two by two cube. A star and IDA star, which both use a pattern database, found the shortest path every time. IDA star used under 6 kilobytes of memory, and A star was a bit faster on the hardest cubes but needed almost a gigabyte. Monte Carlo tree search solved nothing past six moves. A good estimate of the distance to the goal beat a more complex method. Next, I'm scaling up to the three by three by three.  

## Slide 2: 01 · Research question

**Script.** My question is whether more complex search algorithms solve the cube more efficiently, measured by accuracy, run time, and memory. I predicted the most complex one, Monte Carlo tree search, would win. I used the two by two because its 3.6 million positions can be mapped completely, which gives me an answer key.  (about 30 s)

**Judge questions**

Q: Why these four algorithms?  
Simple: Each one searches a different way. BFS tries everything, A* and IDA* use a smart guess, and MCTS tries random moves. Comparing them shows how much a good guess helps.  
Expert terms: uninformed search (BFS), informed or heuristic search (A*, IDA*), sampling-based search (MCTS). The cube is a graph where positions are nodes and moves are edges.  

Q: Why the 2x2 and not the 3x3?  
Simple: The 2x2 is small enough that I could solve every position, so I have an answer key for every test.  
Expert terms: complete state space of 3,674,160 positions, ground truth, God's number is 11 in the half-turn metric.  

## Slide 3: 02 · Variables and controls

**Script.** The algorithm is my independent variable. I measured success rate, extra moves past the shortest path, states searched, run time, and memory. Every solver got the same 178 cubes, ran on the same laptop. Breadth-first search is my control because it uses no estimate.  (about 30 s)

**Judge questions**

Q: Why is BFS the control?  
Simple: It uses no guess at all, so it shows how much work searching takes with no help.  
Expert terms: uninformed baseline, exhaustive search, guaranteed optimal when every move costs the same.  

Q: Why pick cubes by true distance?  
Simple: A 7-move scramble can be only 4 moves from solved. I grouped cubes by real difficulty, 20 at each distance.  
Expert terms: stratified sampling by optimal solution length, fixed random seed (2026) for reproducibility.  

## Slide 4: 03 · Methods

**Script.** Breadth-first search checks every position one move away, then two, and remembers them all. A star and IDA star add an estimate of the moves left, from a table of all 40,320 corner arrangements. It never guesses too high, so they still find the shortest path. MCTS plays random moves and scores them by stickers in place, and that score can mislead it.  

**Judge questions**

Q: How does BFS find the shortest path?  
Simple: It checks every position 1 move away, then 2, then 3. The first time it reaches solved is the shortest way. The cost is memory, because it remembers everything.  
Expert terms: level-order expansion, memory grows exponentially with depth, O(b^d).  

Q: What is the smart guess?  
Simple: A table that says how many moves the corners alone need. The real cube always needs at least that many, so the guess is never too high. That's why A* and IDA* still find the shortest path.  
Expert terms: f(n) = g(n) + h(n), pattern database built from an abstraction (corner permutation, 40,320 entries), admissible and consistent heuristic, relaxed problem.  

Q: Why does IDA* use so little memory?  
Simple: It only remembers the path it's on right now, not every position it has seen.  
Expert terms: iterative deepening on the f-bound, depth-first, memory linear in depth, O(bd), trades some repeated work for memory.  

Q: How does MCTS choose moves?  
Simple: It plays random games from each move and keeps trying the ones that went well, while still testing new ones now and then.  
Expert terms: UCT (UCB1 applied to trees), exploration constant square root of 2, exploration vs exploitation, 20-move random rollouts, non-admissible sticker heuristic, so no optimality guarantee.  

## Slide 5: 04 · Results

**Script.** IDA star, in blue, and A star, in purple, solved all 178 cubes with the shortest solution every time. On the hardest cubes A star was a little faster, because it never checks the same position twice. To do that it has to remember every position it reaches, so its memory climbs to almost a gigabyte. IDA star stays under 6 kilobytes because it keeps only one path. Both MCTS versions drop after four moves and solve nothing past six. Random moves almost never reach solved, so MCTS steers by the sticker score, and a cube can look almost solved while it's still far away.  

**Judge questions**

Q: Why did MCTS fail on harder cubes?  
Simple: Random moves almost never land on solved, so MCTS follows the sticker count. A cube can look almost solved and still be far away.  
Expert terms: sparse reward, misleading non-admissible heuristic, rollouts rarely reach the goal state.  

Q: Why is IDA* fastest and smallest?  
Simple: Its guess cuts out most wrong paths, and it only remembers one path.  
Expert terms: heuristic pruning lowers the effective branching factor, linear memory. In the pilot, IDA* searched a median of 42 nodes vs 21,533 for BFS.  

Q: If A* is faster on hard cubes, why not always use it?  
Simple: A* remembers every position it reaches. On a 9-move cube that was almost a gigabyte. On the three by three it would run out of memory long before it finished, so IDA* is the one that scales.  
Expert terms: A* memory grows with every node it generates, O(b^d). IDA* memory is linear in depth, O(bd). It's a time vs memory trade-off, and it's why Korf (1997) used IDA* for the 3x3.  

Q: Why was A* faster than IDA* on the hardest cubes?  
Simple: Each time IDA* raises its limit, it starts over and checks positions it already saw. A* never repeats a position, so it did less work: a median of 3.7 million positions on 9-move cubes, against 6.2 million for IDA*.  
Expert terms: IDA* re-expands nodes across iterations and through transpositions (different move orders that reach the same state). A* uses a closed set for duplicate detection.  

Q: How do you know the answers are the shortest?  
Simple: I checked every answer against my full map of all positions.  
Expert terms: ground-truth optimal distances from exhaustive BFS. A* and IDA* had zero extra moves over optimal on every cube.  

## Slide 6: 05 · Limits of current results

**Script.** My data shows that on the two by two, a good estimate beat a more complex method. It can't tell me yet whether that holds on the three by three. Breadth-first search stops at five moves, each cube ran once per solver, MCTS used one setting, and I haven't run significance tests.  (about 35 s)

**Judge questions**

Q: Could MCTS do better with more time or tuning?  
Simple: Maybe a little, but its guess is the bigger problem. More random tries mostly repeat the same mistake.  
Expert terms: hyperparameter sensitivity (exploration constant, rollout depth, time budget). Mine is untuned, so a parameter sweep is a next step.  

Q: Why no statistics yet?  
Simple: I wanted every solver on the same cubes first. The tests are planned for winter break.  
Expert terms: Wilcoxon signed-rank test (two solvers on the same cubes) and Friedman test (all solvers at once), both nonparametric. Success rates already have 95% Wilson confidence intervals.  

## Slide 7: 06 · Roadmap to LISEF

**Script.** A star is now in the full 178-cube run. By December 18, I'll finish my abstract with my mentor. Over winter break I'll run Wilcoxon and Friedman tests and add a corner-twist table. January is my paper and first three by three code, February is the trifold, and March is LISEF.  (about 35 s)

**Judge questions**

Q: Is the 3x3 realistic before LISEF?  
Simple: Solving any 3x3 in the fewest moves takes a lot of computing, so I'll start with short scrambles. My 2x2 results stand on their own.  
Expert terms: Korf (1997) used IDA* with pattern databases to find the first optimal solutions to random 3x3 cubes. About 43 quintillion states, God's number 20 (Rokicki et al., 2013).  

Q: How did you add A* without redoing everything?  
Simple: I ran A* by itself on the same 178 cubes, on the same laptop. The other solvers' numbers stayed the same, and A* matched the shortest path on every cube.  

## Slide 8: 07 · Conclusion

**Script.** My hypothesis was partly supported. The two methods with a good estimate, A star and IDA star, found the shortest path every time, and MCTS, the most complex, did not. A better estimate mattered more than a more complex algorithm. This project grew out of my own cubing, I ran every benchmark myself, and my code is on GitHub. Thank you, I'm happy to take questions.  (about 30 s)

**Judge questions**

Q: What's new if these algorithms already exist?  
Simple: I tested every method on the same cubes and checked every answer. That shows a good guess matters more than a complicated method.  
Expert terms: controlled benchmark, heuristic quality vs algorithm complexity, stratified by optimal depth, reproducible with a fixed seed and open-source code.  

Q: What about AI and neural networks, like DeepCubeA?  
Simple: DeepCubeA teaches a neural network to make the guess. It's fast but doesn't promise the shortest path, so I used a table instead.  
Expert terms: learned heuristic, deep reinforcement learning (Agostinelli et al., 2019), not admissible, so no optimality guarantee.  

## Slide 9: Backup · The puzzle

**Script.** Breadth-first search visited all 3,674,160 positions, so I know the true shortest path for every scramble. That's my answer key for checking each solver.  

**Judge questions**

Q: What does optimal mean, and how do you know?  
Simple: Optimal means the fewest moves. I mapped every position, so I know the fewest moves for every scramble.  
Expert terms: exhaustive BFS from the solved state, distance counts match the published table at every depth, God's number 11 in the half-turn metric.  

Q: Why does the 3x3 need 20 moves when the 2x2 needs 11?  
Simple: The 3x3 has edges as well as corners, so it has far more positions to get through.  
Expert terms: about 43 quintillion states vs 3,674,160, God's number 20 in the half-turn metric (Rokicki et al., 2013).  

## Slide 10: Backup · Pilot run (24 cubes)

**Script.** This table sums up all four solvers on 24 cubes. IDA star solved all 24 in the fewest moves with about 3 KB of memory, while breadth-first search needed 540 MB and MCTS solved only 17.  

**Judge questions**

Q: Why do you have a pilot run?  
Simple: It was my first test of all four solvers, on 24 cubes. It showed me what to fix before the bigger 178-cube run.  
Expert terms: the full run groups cubes by optimal distance instead of scramble length, uses the same sample size at every distance, adds 95% Wilson confidence intervals, and reports run time only for solved cases.  

Q: Why measure four things instead of one?  
Simple: Each one catches a different weakness. BFS always finds the shortest path but uses huge memory. MCTS solved 17 cubes but found the shortest path on only 12.  
Expert terms: states generated is hardware-independent, run time depends on hardware, and space complexity decides whether a method scales.  

Q: Why 24 of 24 for IDA*, 23 for BFS, and 17 for MCTS?  
Simple: IDA* never hit a limit. BFS hit the 3-million-state cap I set on one cube, and MCTS ran out of time on 7 cubes.  
Expert terms: resource-bounded search, memory cap, time budget, IDA* uses linear space.  

## Slide 11: Backup · Testing process

**Script.** I tested 178 positions with a fixed seed so anyone can repeat it, and I replayed every solution to check it.  

**Judge questions**

Q: How did you get the true shortest distances?  
Simple: I mapped the whole puzzle first, so I know the right answer for every test cube. Without that, I could only say a solver finished, not that it found the shortest way.  
Expert terms: ground truth, optimality verification, BFS cross-checks every IDA* solution length it covers.  

Q: How did you measure memory fairly?  
Simple: I ran each search a second time without a timer, only to measure memory, so measuring didn't slow down the timed runs.  
Expert terms: peak allocation with Python's tracemalloc, separate untimed reruns with the same seed and iteration count.  

Q: Why replay every solution?  
Simple: To prove each answer really solves the cube.  
Expert terms: solution validation, every solution re-applied to its starting state.  

## Slide 12: Backup · Future work

**Script.** Next is the three by three, with 43 quintillion positions. A second table for corner twist already cut one search from 3,126 positions to 70.  

**Judge questions**

Q: Would you use IDA* on the 3x3?  
Simple: Yes. It worked best on the 2x2 and uses very little memory.  
Expert terms: Korf (1997) used IDA* with pattern databases to find the first optimal solutions to random 3x3 cubes.  

Q: How would you make the guess better?  
Simple: Add a second table for corner twist and use whichever table gives the bigger number. In one test, that cut a search from 3,126 positions to 70.  
Expert terms: multiple pattern databases combined with max, still admissible, a more accurate heuristic means fewer nodes expanded.  

Q: What is weighted A*?  
Simple: It trusts the guess more, so it finishes faster, but the answer can be a little longer than the shortest.  
Expert terms: f = 0.5g + h weights the heuristic by 2, bounded suboptimality, at most 2 times the optimal length.  
