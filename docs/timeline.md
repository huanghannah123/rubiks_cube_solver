# Timeline for the LISEF Experiment

This is a copy of the project timeline. The Google Doc is the original; this copy was last synced on December 30, 2026.

Rationale:

This timeline records my Rubik’s Cube capstone project for LISEF from the first BFS lesson through the virtual judging interview, the start of the 3x3x3 extension, and the remaining LISEF deadlines. The project tests whether more advanced search algorithms (BFS → A\* → IDA\* → pattern-database IDA\* → MCTS) solve the cube more efficiently than basic search, as measured by accuracy (solve success rate), run time, and memory use. The 2x2x2 is the pilot puzzle because its 3,674,160 positions are small enough to search completely, so every method’s result can be checked against the true shortest solution. 

| BFS Solver (Control Group): Build a solver that always finds the shortest solution, to serve as the control and the “answer key” for every other method. Method: Start from the Lesson 1 graph BFS and fix it for Python 3 (print syntax, a visited list that crashed on nodes with no outgoing edges, and a slow list queue replaced with collections.deque). Represent the cube as 8 corners, each with a position (permutation) and a twist of 0, 1 or 2 (orientation). Twists always add up to a multiple of 3\. Program all 18 moves (U, D, L, R, F, B, each as a clockwise turn, counterclockwise ‘ turn, and 2 half turn). Run BFS over cube states, never turning the same face twice in a row, and rebuild the move list from the parent records when the solved state is found. Test the code: every face turned 4 times returns to solved, (R U R’ U’) repeated 6 times returns to solved, and every scramble followed by its inverse is solved.  |  |  |
| :---- | ----- | ----- |
| **2\. IDA\* Solver with Pattern Databases:** Find shortest solutions while searching far fewer positions and using much less memory than BFS. **Method:** Represent the cube as 24 stickers and generate each move by rotating stickers in 3D. Build two heuristic tables (pattern databases) with BFS: one for corner positions only (40,320 states) and one for corner orientation only. Use the larger of the two values as h, which never overestimates. Search with f \= g \+ h and raise the bound each time no solution fits. Prune redundant moves: no same face twice in a row, and only one order for opposite faces  (U D \= D U).  |  |  |
| **3\. Data Collected So Far** Full BFS map: all 3,674,160 positions reached; the hardest positions need 11 moves (God’s number for the 2x2x2 \= 11); every depth count matches the published table. Optimized BFS returns the same solution lengths as the original bfs\_solve() (tested on 15 scrambles). IDA\* solutions match BFS shortest lengths (tested on 10 scrambles). The step-by-step IDA\* in the simulator checks exactly the same number of nodes and returns the same solutions as our IDAStarSolver (tested on 12 scrambles). Sticker colors in both simulators match an independent 3D cube model for all 18 moves.  |  |  |

**Timeline: Start of Project to October 28**   
**Phase 1: Learning and BFS Foundations (Early October)**   
The goal here was to learn breadth-first search and build a working BFS solver for the 2x2x2, so it could serve as the control group and answer key for every other method. 

| Date  | Activity  | Data Collection/Output  | Who |
| :---- | :---- | :---- | :---- |
| Early Oct  | Lesson 1: Learned breadth-first search on a simple graph. | Graph BFS code from the lesson.  | Me |
| Early Oct  | Lesson 2: Fixed graph BFS for Python 3\. Built the Cube class (8 corners with permutation \+  orientation) and programmed all 18 moves. | cube2x2\_bfs.py, Parts 1-4. Found and fixed a lesson error: the U move table was actually U'. | Me |
| Early Oct  | Built the BFS solver and  automated tests. | cube2x2\_bfs.py, Parts 5-6. All tests pass: each face turned 4 times \= solved, (R U R' U') 6 times \= solved, scramble \+ inverse \= solved. | Me |
| Oct 12  | Defined the project as my LISEF capstone. Chose the 2x2x2 as the pilot puzzle before scaling to the 3x3x3. | Project focus and scope.  | Me |

**Phase 2: Research and Experimental Design (Oct 12 \- Oct 23\)**   
The goal here was to find reliable sources on every algorithm in the progression and plan a fair test of every method.

| Date  | Day  | Activity  | Data Collection/Output  | Who |
| :---- | :---- | :---- | :---- | :---- |
| Oct 12-16  | Mon-Fri  | Collected and vetted research sources on search algorithms, the cube as a search problem, pattern databases, MCTS, and  reinforcement learning. | 20 free-access sources with summaries (peer-reviewed papers, textbooks,  preprints, expert websites). | Me |
| Oct 16  | Fri  | **DEADLINE:** 20 Research sources and annotated | Sources list submitted.  | Me |
| Oct 14-23  | Wed-Fri  | Wrote the Research Question, Hypothesis, Rough Experimental Design, and Initial Supply List. | Six-algorithm progression; independent and dependent variables; constants; test plan of 50 scrambles at each length 1-11 (550 total)  with a fixed seed; 10-second limit per solve. | Me |
| Oct 23  | Fri  | **DEADLINE:** Research Question, Hypothesis, Rough Experimental Design | Research Design Table submitted.  | Me |

**Phase 3: IDA\* Solver and Verification (Mid October \- Oct 28\)**   
The goal here was to build the first advanced method, check it against BFS, and build visual simulators to show judges how each search works.

| Date  | Day  | Activity  | Data Collection/Output  | Who |
| :---- | :---- | :---- | :---- | :---- |
| Mid-late Oct  | TBD  | Programmed IDA\* with the 24-sticker cube, two pattern databases (corner positions and corner orientation), and  opposite-face move pruning. | cube2x2\_ida.py. Example scramble (R U R2 F D F2 U) solved and verified. | Me |
| Oct 24-25  | Sat-Sun  | Built the BFS simulator with an optimized integer BFS. Mapped the entire state space. | cube\_simulator.py. All 3,674,160 positions reached; hardest positions need 11 moves (God's number \= 11); every depth count matches the published table. Optimized BFS \= original BFS on 15 scrambles. | Me |
| Oct 25  | Sun  | Built the IDA\* simulator and its tests. | ida\_simulator.py. Same node counts and solutions as IDAStarSolver on 12  scrambles. IDA\* \= BFS shortest length on 10 scrambles. Sticker colors match a 3D model for all 18 moves. | Me |
| Oct 28  | Wed  | **Two methods complete** (BFS control and pattern-database IDA\*), both tested and verified. | This timeline.  | Me |

**Timeline: October 29 to December 11**  
**Phase 4: Building the Other Solvers and the Main Benchmark (Oct 29 \- Dec 11\)**  
The goal here was to add A\* and MCTS, test every solver on the same positions grouped by true distance, prepare for the virtual judging interview, and start the 3x3x3 extension.

| Date | Day | Activity | Data Collection/Output | Who |
| :---- | :---- | :---- | :---- | :---- |
| Nov 2 | Mon | Rewrote the research proposal with the 3x3x3 as the goal and the 2x2x2 as the pilot. | Research proposal with a six-phase schedule. | Me |
| Early Nov | Mon-Fri | Wrote the MCTS solver and added an MCTS source to my source list. Ran the first 2x2x2 benchmark. | rubiks\_cube\_mcts.py. MCTS solved 17 of 25 test scrambles. | Me |
| Nov 15 | Sun | Mentor meeting. Tested improved MCTS heuristics on 35 scrambles and made the plot labels larger. | The better heuristic raised MCTS's completion rate but not its shortest-path rate. IDA\* stayed best. | Me, Vadim |
| Nov 16 | Mon | Updated the Research Design Table, Research Plan, abstract draft, and Forms 1A and 2A. | Draft forms and plan. | Me |
| Nov 22 | Sun | Built the main benchmark: 178 positions grouped by true distance (1 to 9 moves), with Wilson confidence intervals and peak memory. | isef\_benchmark.py. IDA\* solved all 178 at the shortest path. MCTS success dropped sharply past 4 to 6 moves. | Me |
| Nov 24 | Tue | Assembled the SRC forms and wrote the Research Plan addendum. | Draft SRC PDF and addendum. | Me, Glavan |
| Nov 30 | Mon | Reran every benchmark on my laptop so all results come from one machine. Dropped reinforcement learning and revised the hypothesis. | Slides, README, and abstract all match the 178-position results. | Me |
| Dec 1-4 | Tue-Fri | Cut the presentation to 5 minutes and combined the results graphs into one slide. Practice run with Vadim. | Practice time 4:20. Added figure locations to the results script. | Me, Vadim |
| Dec 6 | Sun | Added A\* to the main benchmark on the same 178 positions. Built a Q\&A doc for judge questions. | A\* solved all 178 at the shortest path. On 9-move cubes: median 10.1 s (A\*) vs. 14.7 s (IDA\*), about 927 MB vs. under 6 KB of memory. | Me |
| Week of Dec 7 | Mon-Fri | Virtual judging interview. | 5-minute script and Q\&A answers. | Me |
| Dec 9-10 | Wed-Thu | Started the 3x3x3 extension with DeepCubeA and its pretrained network. Updated old code and ran a 20-position test. | 19 of 20 solved at the shortest length. A 21-move position took 176 s and 1,369,536 states. | Me |

**Upcoming: December 12 to LISEF**  
The goal here is to finish the 3x3x3 test and submit every LISEF upload on time.

| Date | Day | Activity | Data Collection/Output | Who |
| :---- | :---- | :---- | :---- | :---- |
| Dec 13 | Sun | Still to do: push the 3x3x3 code and results to GitHub. | 3x3x3 results and graphs. | Me |
| Dec 18 | Fri | **DEADLINE:** Send the LISEF abstract to Vadim for review. | Abstract with the 178-position and A\* results. | Me, Vadim |
| Jan 5 | Tue | Finish the AI prompt log and update the Research Plan addendum. (The research paper went on Zenodo on December 24.) | Prompt log and final addendum. | Me |
| Jan 9 | Sat | Record the video and upload it to YouTube as unlisted. Collect signatures on all forms. | Video link and signed SRC PDF. | Me, Glavan |
| Jan 12 | Tue | **DEADLINE (3:00 pm):** Upload to LISEF: Project SRC PDF, Research Plan, Media Release, Virtual Fair Information for Judges, and the video link. | All uploads submitted as PDFs under 20 MB. | Me |
| TBD | TBD | LISEF virtual judging. | Final presentation. | Me |
| Jan 22 | Fri | **DEADLINE (5:00 pm):** NYSSEF registration closes. | Registration confirmed. | Me |
| Jan 29 | Fri | **DEADLINE (5:00 pm):** Upload the abstract, research paper, video link, and ISEF paperwork for NYSSEF. | NYSSEF uploads submitted. | Me |
| TBD | TBD | NYSSEF. | Final presentation. | Me |
