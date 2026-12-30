# Presentation script and judge questions

These are the speaker notes from my judging slides (13 slides: 9 main and 4 backup), copied from the Google Slides deck. Every number matches the 178-position results in `cube_solver/isef_results/summary.txt` and the 24-cube pilot in `cube_solver/four_solver_results/four_solver_summary.txt`. Last synced on December 30, 2026.

## Slide 1: Title · A Comparative Analysis of Heuristic and Pattern Database Search Algorithms for Optimal Solving of the Rubik's Cube State Space

Hi, I'm Hannah Huang, a senior at Friends Academy. I've competed in Rubik's Cube competitions since 2021. Speedcubers solve with memorized algorithms, and computers solve puzzles with search algorithms. I wanted to know which search method finds the shortest solution fastest, so I tested four of them on the two by two by two cube.

_______________________________________________

Elevator pitch (30 second presentation):
Hi, I'm Hannah Huang, and I've competed in Rubik's Cube competitions since 2021. My project asks which computer search method solves a cube most efficiently. I tested four solvers in Python on 178 two by two by two cubes, picked by their true distance from solved. A star and IDA star found the shortest solution every time, and IDA star used under 6 kilobytes of memory. Monte Carlo tree search solved nothing past 6 moves. A good estimate of the distance to the goal beat a more complex method. Next, I'm scaling up to the three by three by three.

## Slide 2: 01 · Research Question · Research question and Hypothesis

My question is whether more complex search methods beat basic search. I compared them on accuracy, run time, and memory. The four methods go from simplest to most complex: breadth-first search, A star, IDA star, and Monte Carlo tree search, or MCTS. I predicted the more complex methods would find the shortest path with less work and less memory than breadth-first search. I expected the most from MCTS, because it's the method behind game AI like AlphaGo. This matters because route planners, robots, and game AI all use these methods, and the two by two is small enough that I can check every answer.

Why compare BFS, A*, IDA*, and MCTS? (slide 2)
Short: Each one searches a different way. BFS checks everything with no hints. A* and IDA* use an estimate of how far the goal is. MCTS uses random trial runs. Comparing them shows how much a good estimate helps.
Detailed: The cube is a graph, where positions are nodes and moves are edges. BFS is uninformed search, A* and IDA* are informed search, and MCTS is sampling-based search with no guarantee of the shortest path. The 2x2x2 is small enough to check every answer against the true shortest solution.

## Slide 3: 02 · Methods: Variables · Variables and controls

My independent variable is the algorithm. For each cube I measured whether it got solved, how many extra moves it used, how many positions it checked, the run time, and the peak memory. To keep it fair, every solver got the same 178 cubes, the same 18 moves, the same code, and the same laptop. Accuracy means solving in the shortest possible number of moves.

Why is BFS the control?
Short: It has no guess, so it shows what search looks like without a heuristic. It also always finds the shortest path, so it's a fair baseline.

Why 20 cubes at each distance?
Short: Harder cubes behave differently from easy ones. Equal numbers at each distance let me compare the solvers at every difficulty. The fixed seed, 2026, lets anyone repeat the test.

## Slide 4: 02 · Methods · How each algorithm searches

Breadth-first search is my control. It checks every position one move away, then two moves, and so on, so the first solution it finds is the shortest. The cost is memory, because it saves everything. A star and IDA star add a guess of how many moves are left. My guess comes from a table of all 40,320 corner arrangements. The guess never runs too high, so both still find the shortest path. IDA star keeps only its current path in memory. MCTS plays random moves and follows the ones that looked best.

How does BFS guarantee the shortest path, and what limits it? (slide 3, BFS row)
Short: BFS spreads out in rings, checking every position 1 move away, then 2, then 3. The first time it reaches solved, that's the shortest route. The cost is memory, because it stores everything it visits.
Detailed: BFS expands level by level, and every move costs the same, so the first goal it finds is the closest one. The stored states grow exponentially with depth. On slide 6, BFS checked a median of 21,533 positions and peaked at 540 MB, and I capped it at 3 million states.

What are g(n) and h(n)? (slide 3, A* row)
Short: g is the number of moves I've already made. h is an estimate of the moves left. A* always works on the position with the smallest total first, so it heads toward the solution.
Detailed: f(n) is the estimated length of a full solution through n. My h comes from the corner-permutation table, which holds exact distances for all 40,320 corner arrangements (max 7, mean 4.72). On slide 6, the estimate cut the median from BFS's 21,533 positions to 144 for A* and 42 for IDA*.

What is an admissible heuristic? (slide 3)
Short: It never overestimates. It can guess too low but never too high, and that's what lets A* and IDA* promise the shortest path.
Detailed: My table ignores corner twist, which makes the puzzle easier. Solving the full cube takes at least as many moves as solving the easier version, so the table never overestimates. MCTS's heuristic, the fraction of stickers in place, is not admissible (MCTS row), and that's one reason it can't guarantee the shortest path.

How does your MCTS balance exploration and exploitation? (slide 3, MCTS row)
Short: My UCT score has two terms. The first is the reward, the average result of past tries through that move, which favors moves that have worked. The second is exploration, which is bigger for moves that haven't been tried much. Adding them balances trying new moves against repeating good ones. I used the standard constant, square root of 2, and didn't tune it.
Detailed: Each rollout plays 20 random moves and earns 1 if it reaches solved, otherwise 0.5 times the fraction of stickers in place. Random rollouts almost never reach the goal state, so the reward comes almost entirely from the sticker heuristic, which isn't admissible. That's why MCTS falls off after 4 moves, and why tuning the constant alone wouldn't fix it. Testing other constants is a next step.

## Slide 5: 03 · Results · Results on all 178 test positions

These are my main results on all 178 cubes. A star and IDA star, in purple and blue, solved every cube in the fewest moves. On the hardest cubes A star was a little faster, because it never checks a position twice. To do that it remembers every position. IDA star stayed under 6 kilobytes because it keeps one path. Both MCTS versions dropped after 4 moves and solved nothing past 6. Random moves almost never reach solved, so MCTS follows a score that can make a cube look close when it's still far away.

QUESTIONS (say the simple answer first; add the expert terms if the judge is technical)

Q: Why did MCTS fail on harder cubes?
Simple: Random moves almost never land on solved, so MCTS follows the sticker count. A cube can look almost solved and still be far away.
Expert terms: sparse reward, misleading non-admissible heuristic, rollouts rarely reach the goal state.

Q: Why is IDA* fastest up to 7 moves, and why does it use the least memory?
Simple: Its guess cuts out most wrong paths, and it only remembers one path.
Expert terms: heuristic pruning lowers the effective branching factor, linear memory. In the pilot, IDA* searched a median of 42 nodes vs 21,533 for BFS.

Q: If A* is faster on hard cubes, why not always use it?
Simple: A* remembers every position it reaches. On a 9-move cube that was almost a gigabyte. On the three by three it would run out of memory long before it finished, so IDA* is the one that scales.
Expert terms: A* memory grows with every node it generates, O(b^d). IDA* memory is linear in depth, O(bd). It's a time vs memory trade-off, and it's why Korf (1997) used IDA* for the 3x3.

Q: Why was A* faster than IDA* on the hardest cubes?
Simple: Each time IDA* raises its limit, it starts over and checks positions it already saw. A* never repeats a position, so it did less work: a median of 3.7 million positions on 9-move cubes, against 6.2 million for IDA*.
Expert terms: IDA* re-expands nodes across iterations and through transpositions (different move orders that reach the same state). A* uses a closed set for duplicate detection.

Q: How do you know the answers are the shortest?
Simple: My table never overestimates, so A* and IDA* have to return a shortest solution. BFS confirmed every cube up to 5 moves, and A* matched IDA* on all 178.
Expert terms: admissible and consistent heuristic, an independent BFS check on 98 positions, and A* and IDA* agreement on all 178.

Q: Why do you have two different MCTS versions?
Simple: My second MCTS version uses a corner-aware score: how many corners are in the right place, how many stickers are right, and how many corners are fully solved. I wanted to know whether MCTS failed only because its sticker score was bad. It still failed after 4 moves, so the problem is the random rollouts and how MCTS uses the estimate. In a separate 35-cube test, I also gave MCTS the same pattern database as A* and IDA*. It finished more cubes but still missed the shortest path.
Expert terms: controlled ablation, since only the heuristic changed. MCTS averages the estimate as a reward, while A* and IDA* use it as a bound to prune paths. At 5 moves, the corner version solved 4 of 20 cubes, against 12 of 20 for the sticker version.

## Slide 6: 03 · Results: Pilot Run, All Four Solvers · IDA* solved all 24 pilot cubes using 3 KB

After, I ran a smaller pilot with all four solvers on 24 cubes. IDA star solved all 24 using about 3 kilobytes. Breadth-first search needed 540 megabytes, and MCTS solved only 17.

Why measure all four metrics? (slides 5 and 6)
Short: Each one catches a different weakness. BFS always finds the shortest path but uses huge memory. MCTS solved 17 cubes but found the shortest path on only 12.
Detailed: States generated measures how well the estimate prunes, independent of my laptop. Runtime depends on hardware. Memory decides whether a method can scale up at all. On slide 6, BFS peaked at 540 MB and IDA* at 0.003 MB.

Why 24/24 for IDA*, 23 for BFS, and 17 for MCTS? (slide 6)
Short: IDA* has a good estimate and keeps only its current path, so it never ran into a limit. BFS hit the 3-million-state cap I set on one cube. MCTS ran out of its 5-second limit on 7 cubes without finding a solution.
Detailed: IDA*'s memory grows only with the length of its path. BFS's memory grows exponentially, so the cap was there to protect my laptop. MCTS depends on random rollouts with a heuristic that isn't admissible, and in a state space this large, random play rarely reaches solved.

## Slide 7: 04 · Discussion · What's new, the limits, and why it matters

What's new in my design is that I grouped the test cubes by their true distance from solved. IDA star found those distances, breadth-first search confirmed them up to 5 moves, and A star matched all 178. That's how I can grade each solver on the shortest path and see where MCTS breaks down. My project has limits. I only tested the two by two, my times come from one laptop, and I didn't tune MCTS. The impact is that a good guess beat a complex method.

What would you do differently?
Short: Tune the MCTS exploration constant, run the solvers on a second computer, and run the 550-cube benchmark.

## Slide 8: 04 · Broader Applications · Where the same trade-offs come up

With the cube I can check whether an answer is the shortest one. Most real problems don't let you do that. Warehouse robots are one example. Each robot needs a short path to its shelf without blocking the others. A star used about 927 megabytes at 9 moves and IDA star used about 5 kilobytes, so a robot with a small computer might not have room for A star. Pattern databases also work outside puzzles, like general planning problems. Some language models use tree search too, and the reward that guides the search is an open research question. I did not test robots or language models in this project.

## Slide 9: 05 · Conclusion · A* and IDA* found the shortest path on every cube. IDA* used far less memory.

My hypothesis was partly supported. A star and IDA star beat breadth-first search, and MCTS, the most complex method, did the worst. A better heuristic mattered more than a more complex algorithm. Next, I'm scaling up to the three by three. Thank you for watching.

## Slide 10: Backup · The Puzzle · The hardest of 3,674,160 positions needs 11 moves

Breadth-first search visited all 3,674,160 positions, and my counts match the published table. That checks my 8-corner cube model, which holds one corner still. My 178-cube test uses a separate 24-sticker model, so this map did not grade it.

What does optimal mean, and how do you know? (slide 10)
Short: Optimal means the shortest path. My table never overestimates, so IDA* has to return a shortest solution, and BFS confirmed it up to 5 moves.
Detailed: My distance counts match the published table at every depth, and the hardest positions need 11 moves. That map holds one corner still. My benchmark accepts one solved orientation, so 36 of the 178 cubes are closer to solved under the usual count.

## Slide 11: Backup · Testing Process · How I tested the solvers

I tested 178 positions with a fixed seed so anyone can repeat it, and I replayed every solution to check it.

How did you get the true optimal distances, and why do they matter? (slides 10 and 11)
Short: IDA* solved each scramble, and its solution length is the true distance. BFS confirmed it up to 5 moves, and A* matched it on all 178. Without that, I could only tell whether a solver found a solution. I couldn't tell whether it found the shortest one.
Detailed: I chose the 178 test cubes by true distance, 20 at each depth from 2 to 9 plus all 18 one-move positions, using a fixed random seed of 2026 so anyone can repeat the test (slide 11). Ground truth is how I can report that MCTS solved 17 of 24 cubes on slide 6 but found the shortest path on only 12 of them.

## Slide 12: Backup · Future Work · Next steps

Next is the three by three, with 43 quintillion positions. A second table for corner twist already cut one search from 3,126 positions to 70.

Would you use IDA* on the 3x3x3? (slide 12)
Short: Yes. IDA* would be my starting point. Korf used it with pattern databases in 1997 to find the first optimal solutions to random 3x3 cubes.
Detailed: The 3x3 has about 43 quintillion positions, so BFS is out. A stronger heuristic helps a lot. Adding a corner-orientation table with h = max(h1, h2) cut one search from 3,126 positions to 70. If a judge asks about DeepCubeA (Agostinelli et al., 2019): it trains a neural network to estimate h(n) and uses it in weighted A*, so it doesn't guarantee the shortest path. My 2x2x2 comparison uses pattern databases because they do guarantee it. For the 3x3x3 extension, I started with DeepCubeA's pretrained network, and it solved 19 of my first 20 test positions at the shortest length.

## Slide 13: Backup · References · References on the Slides

Backup only. If a judge asks where an idea came from, point to the paper on this slide.
