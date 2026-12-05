---
title: "Unit 2 Problem Solving and Search"
sidebar_label: "Unit 2: Problem Solving and Search"
---

Search means checking possible choices to reach a goal. This unit explains common search methods. It also gives the exact water jug and letter-sum problems from the papers.

Counts are in [01 Important Topics and Repeated Questions](./important-topics.md). A short extra answer on Dijkstra is in [05 Extra Old Paper Questions](./extra-questions.md).

## Answer 1 Problem solving state space and water jugs {#answer-1-problem-solving-state-space-and-water-jugs}

**Study first:** Problem solving or state space was asked in 3 papers. Water jugs were directly asked in December 2024.

**Question:** Explain AI problem solving and state space. Solve the four-litre and three-litre jug problem.

### Meaning {#meaning}

Problem solving means finding actions that change a starting situation into a wanted situation.

A **state** describes the situation at one moment. A **state space** is the set of possible states. A **goal** is the result we want. An **action** changes one state to another.

For a maze, a state can be the current room. An action can be moving through a door. The goal can be reaching the exit.

### Steps in problem solving {#steps-in-problem-solving}

1. Understand the task and its limits.
2. Describe the starting state.
3. Describe the goal test.
4. List the allowed actions.
5. Give each action a cost if needed.
6. Choose a search method.
7. Search for a path to the goal.
8. Check and use the result.

A path is the order of states and actions. A solution may need the shortest path, cheapest path, or just a valid path. This choice changes the suitable method.

### Water jug problem {#water-jug-problem}

We have a four-litre jug and a three-litre jug. There are no marks inside them. We may fill, empty, or pour between the jugs. We need exactly two litres in the four-litre jug.

Write a state as `(x, y)`. Here x is water in the four-litre jug, and y is water in the three-litre jug.

- Start: `(0, 0)`.
- Limits: `0 <= x <= 4` and `0 <= y <= 3`.
- Goal: `x = 2`.

### Allowed actions {#allowed-actions}

Fill either jug completely. Empty either jug. Pour from one into the other until the source is empty or the destination is full.

For pouring from the four-litre jug, transfer `min(x, 3-y)`. For pouring the other way, transfer `min(y, 4-x)`. This keeps every state within its limits.

### Worked solution {#worked-solution}

| Step | Action | State |
| --- | --- | --- |
| 0 | Start empty | `(0, 0)` |
| 1 | Fill the three-litre jug | `(0, 3)` |
| 2 | Pour it into the four-litre jug | `(3, 0)` |
| 3 | Fill the three-litre jug again | `(3, 3)` |
| 4 | Pour until the four-litre jug is full | `(4, 2)` |
| 5 | Empty the four-litre jug | `(0, 2)` |
| 6 | Pour the remaining two litres into it | `(2, 0)` |

At step four, only one litre fits into the larger jug. So two litres remain in the smaller jug. The last two actions move that water to the larger jug.

### Search and planning {#search-and-planning}

Search can treat actions as links between whole states. Planning often describes actions by their needs and effects. Both aim to reach a goal. Planning is explained further in Unit 4.

**For 10 to 15 marks:** Define the terms, explain the problem-solving steps, give the jug state form and actions, and show the full solution table.

## Answer 2 Production systems and forward and backward chaining {#answer-2-production-systems-and-forward-and-backward-chaining}

**Study next:** Production systems appear in 2 papers. Forward and backward chaining also appear in 2 papers.

**Question:** Explain a production system and compare forward and backward chaining.

### Meaning {#meaning-1}

A production system stores knowledge as **IF THEN rules**. The IF part gives a condition. The THEN part gives a result or action.

Example: IF a device has no power, THEN check its power supply.

The word production here means a rule. It does not mean making goods in a factory.

### Main parts {#main-parts}

| Part | Work |
| --- | --- |
| Rule set | Keeps IF THEN rules |
| Working memory | Keeps current facts |
| Control method | Chooses which matching rule to use |
| Inference engine | Applies the chosen rule and updates facts |

An inference is a new conclusion reached from known facts. The inference engine is the part that does this reasoning work.

### Working cycle {#working-cycle}

1. Compare current facts with rule conditions.
2. Find rules that match.
3. If several match, choose one.
4. Apply it and add or change facts.
5. Repeat until the goal is reached or no useful rule remains.

Choosing among matching rules is called **conflict resolution**. We can use a rule priority or another clear method. Keep track of used facts and rules to avoid endless repetition.

### Forward chaining {#forward-chaining}

Forward chaining starts with facts and moves towards conclusions. It is also called data-driven reasoning.

Use these facts and rules:

```text
Fact: Asha has an ID card.
Rule 1: Has an ID card → Can enter the library.
Rule 2: Can enter the library → Can use the reading room.
```

First apply Rule 1. Then apply Rule 2. We conclude that Asha can use the reading room.

This method is useful when many facts arrive and we want to know what follows.

### Backward chaining {#backward-chaining}

Backward chaining starts with a goal and asks what would make it true. It is also called goal-driven reasoning.

Goal: can Asha use the reading room? Rule 2 needs library entry. Rule 1 needs an ID card. The known fact confirms the ID card. So the goal is proved.

This method is useful for answering a specific question.

### Comparison {#comparison}

| Point | Forward | Backward |
| --- | --- | --- |
| Start | Known facts | Wanted conclusion |
| Direction | Facts to goal | Goal to needed facts |
| Main question | What follows from these facts | What supports this goal |
| Useful when | Many possible conclusions matter | One question matters |
| Possible limit | Can derive unneeded facts | Can repeat subgoals without good control |

### Benefits and limits {#benefits-and-limits}

Rules are easy to read and change. Adding one rule may extend the system. But many rules can clash or make search slow. A rule system only knows the facts and rules it has.

Frames store structured records rather than mainly action rules. Unit 3 compares them with production systems.

**For 10 to 15 marks:** Give the meaning and parts, explain the cycle, show both chaining methods on the same example, and compare their uses and limits.

## Answer 3 Depth first and breadth first search {#answer-3-depth-first-and-breadth-first-search}

**Study next:** This group appears in 2 of 5 papers.

**Question:** Explain DFS and BFS and compare them.

### Meaning {#meaning-2}

A search tree shows choices from a starting state. A **node** is a state or search point. A **child** is a next choice. The **depth** is the number of links from the start.

Use this tree. Visit children from left to right.

```text
        S
       / \
      A   B
     / \ / \
    C  D E  F
```

### Breadth first search {#breadth-first-search}

BFS checks the shallowest waiting nodes first. It explores one level before going deeper.

Steps:

1. Put the start in a queue.
2. Remove the oldest waiting node.
3. Test whether it is the goal.
4. Add its unvisited children at the end.
5. Repeat until a goal is found or the queue is empty.

A **queue** gives out the item added first. BFS order for this tree is `S, A, B, C, D, E, F`.

If all links have the same cost, BFS finds a path with the fewest links. If costs differ, fewest links does not always mean cheapest.

### Depth first search {#depth-first-search}

DFS follows one branch deeply before trying another. It can use a stack or recursive calls.

Steps:

1. Put the start on a stack.
2. Remove the most recently added node.
3. Test whether it is the goal.
4. Add its children so the wanted next child is taken first.
5. Return to other branches when a branch ends.

A **stack** gives out the item added last. DFS order here is `S, A, C, D, B, E, F` when we choose the left child first.

### Comparison {#comparison-1}

| Point | BFS | DFS |
| --- | --- | --- |
| Order | Level by level | One branch deeply |
| Main storage | Queue | Stack or saved calls |
| Memory on wide trees | Can be large | Often smaller |
| Fewest-link answer | Yes, with equal link costs | Not guaranteed |
| Infinite deep branch | Still explores shallow levels | Can get stuck |

### Time and memory {#time-and-memory}

In a finite graph with a visited set, both can check all reachable nodes and links. We write this as O(V + E), where V is nodes and E is links.

In a search tree, BFS storage can grow very quickly with depth. DFS can save a path and waiting siblings, so it often needs less memory. But lower memory does not make its first answer best.

### Repeated states {#repeated-states}

Use a visited set when searching a graph. Otherwise a cycle such as A to B to A may be followed repeatedly. DFS is complete on a finite graph with suitable visited-state handling. It is not complete on every unlimited search tree.

**For 10 to 15 marks:** Explain the terms, give both algorithms and the tree orders, compare the methods, and discuss cost, memory, cycles, and completeness.

## Answer 4 Heuristic search best first search and A star {#answer-4-heuristic-search-best-first-search-and-a-star}

**Study first:** A* appears in 4 of 5 papers. June 2025 asks about high and low estimates.

**Question:** Explain heuristic search and A*. Show how estimates affect A*.

### Meaning {#meaning-3}

A **heuristic** is an estimate used to guide a search. In route finding, straight-line distance can estimate how far the goal is.

A **best first** method chooses the waiting option with the best score. Different scores give different methods.

Greedy best first search uses only the estimated remaining cost, `h(n)`. A* also includes the cost already spent.

### A star formula {#a-star-formula}

```text
f(n) = g(n) + h(n)
g(n) = cost from the start to n
h(n) = estimated remaining cost
f(n) = estimated total cost through n
```

Choose the waiting node with the smallest f value. A smaller score means a cheaper estimated route.

### Steps {#steps}

1. Put the start in the waiting list, often called OPEN.
2. Choose the node with the lowest f.
3. If it is the goal, return its path.
4. Otherwise check its next states.
5. Calculate each new cost and score.
6. If a cheaper route to an old state is found, update it.
7. Repeat until a goal is selected or no choices remain.

For graph search, either use a consistent heuristic or allow a state to be reopened when a cheaper path is found. Do not simply throw away every repeated state.

### Worked example {#worked-example}

The directed links and costs are:

```text
S → A : 1       S → B : 4
A → C : 2       B → C : 1
C → G : 3
```

Let `h(S)=5`, `h(A)=4`, `h(B)=3`, `h(C)=2`, and `h(G)=0`.

| Selected node | g | h | f | Result |
| --- | --- | --- | --- | --- |
| S | 0 | 5 | 5 | Add A and B |
| A | 1 | 4 | 5 | Add C with g=3 |
| C | 3 | 2 | 5 | Add G with g=6 |
| G | 6 | 0 | 6 | Goal selected |

B waits with f=7. The chosen path is `S → A → C → G`. Its cost is `1 + 2 + 3 = 6`. The route through B costs eight.

### Low and high estimates {#low-and-high-estimates}

A heuristic is **admissible** when it never gives a cost above the true cheapest remaining cost. In easy words, it does not overestimate.

A low estimate can cause extra search. But it does not by itself lose the cheapest-answer guarantee when the other A* conditions are met. With `h=0`, A* becomes uniform cost search.

A high estimate may make the method skip a genuinely cheap route. Then it can return a more expensive answer.

For example, there are routes `S→A→G` of cost four and `S→B→G` of cost six. If A gets an estimate of 100 and B gets zero, A* may choose the six-cost goal before exploring A.

A **consistent** heuristic obeys `h(n) <= cost(n,m) + h(m)` for every link. It keeps the estimate changes in line with actual step costs.

### Benefits and limits {#benefits-and-limits-1}

A good estimate can save much search. But OPEN can use a lot of memory. A poor estimate may save little work. Standard optimality claims also need suitable cost and search conditions; positive step costs bounded away from zero are a common sufficient condition for unlimited searches.

**For 10 to 15 marks:** Define heuristic search, explain f=g+h, give steps and a full table, compare greedy search, and explain low and high estimates.

Reference for the estimate rules: [Berkeley AI notes on informed search](https://inst.eecs.berkeley.edu/~cs188/textbook/search/informed.html).

## Answer 5 Hill climbing and its problems {#answer-5-hill-climbing-and-its-problems}

**Study first:** Asked in 4 of 5 papers.

**Question:** Explain steepest ascent hill climbing, its problems, and ways to handle them.

### Meaning {#meaning-4}

Hill climbing improves the current state by moving to a better neighbour. A neighbour is a state reached by one allowed change.

It is a **local search** method. It mainly looks near the current state instead of keeping every possible path.

Suppose a score measures quality. A higher score is better. Hill climbing tries to increase this score. If the score is a cost, reverse the comparison and prefer a lower cost.

### Steepest ascent steps {#steepest-ascent-steps}

1. Start with an initial state.
2. Generate its neighbours.
3. Find the neighbour with the highest score.
4. If it is not better, stop.
5. Otherwise make it the current state and repeat.

Simple hill climbing may accept the first better neighbour. Steepest ascent compares all neighbours and takes the best one.

### Example {#example}

Current score is ten. Its neighbour scores are 12, 15, and 11. Choose 15. From there, the neighbour scores are 16, 14, and 13. Choose 16. If every next neighbour has score 16 or less, strict hill climbing stops.

This does not prove that 16 is the best score anywhere. A score of 25 might exist beyond a move that first lowers the score.

### Three common problems {#three-common-problems}

| Problem | Easy meaning | Possible response |
| --- | --- | --- |
| Local maximum | Better than nearby states, but not best overall | Restart from another state |
| Plateau | Many nearby states have the same score | Allow a limited number of sideways moves |
| Ridge | Better states lie along a direction that simple moves do not follow well | Use other moves or a wider search |

### Ways to improve the search {#ways-to-improve-the-search}

**Random restart** tries several starting states. It reduces the chance of being stuck in one poor area.

**Sideways moves** allow equal-score moves for a limited time. A limit helps stop endless wandering on a plateau.

**Stochastic choices** choose among possible moves with some randomness. This can explore different routes.

**Simulated annealing** sometimes accepts a worse move, especially early in the search. This can help leave a local maximum. It uses its own control rule and is not the same as strict hill climbing.

### Good points and limits {#good-points-and-limits}

Hill climbing is simple and often uses little stored history. It can be useful for timetables and other large choice problems when a quality score is available.

It does not generally guarantee finding a solution or the best one. The result depends on the start, score, and allowed moves. Checking many neighbours can also cost time.

**For 10 to 15 marks:** Define the method, give the algorithm and score example, explain the three problems with fixes, and compare simple and steepest ascent versions.

## Answer 6 AND OR graphs and AO star {#answer-6-and-or-graphs-and-ao-star}

**Study first:** AND OR graphs or AO* appear in 3 papers.

**Question:** Explain problem reduction, AND OR graphs, and AO* search with an example.

### Meaning {#meaning-5}

Some problems have a choice of solutions. Others need several smaller tasks to be completed together.

An **OR choice** needs one successful option. An **AND choice** needs all tasks in that option.

Breaking a problem into smaller tasks is called **problem reduction**.

For example, to contact someone, we may call OR email. To make a sandwich, we need bread AND filling. A full answer may therefore be a solution graph, not just one path.

### AO star idea {#ao-star-idea}

AO* uses estimates to guide search through an AND OR graph. It marks the cheapest-looking partial solution. When a task is expanded, it updates costs back towards the start.

For a simple additive-cost problem:

- An OR node takes the minimum among alternatives.
- An AND option adds the costs of all required child tasks and links.

Do not use a minimum for the children that must all be solved.

### Steps {#steps-1}

1. Start with the root and an estimated cost.
2. Follow the marked best partial solution.
3. Expand an unsolved leaf on it.
4. Give new children estimates, or zero for solved goals.
5. Recalculate parent costs using OR minimum and AND sum.
6. Change marks if a different option is now cheaper.
7. Mark an AND option solved only when all its required children are solved.
8. Stop when the root is solved or no solution is possible.

This is the usual basic version for an acyclic graph. Acyclic means no path returns to an earlier node. Cycles need extra handling.

### Cost example {#cost-example}

Root S has two alternatives:

```text
Option 1: solve A
Option 2: solve BOTH B and C
```

Each link costs one. Suppose estimates are A=5, B=1, and C=2.

| Option | Estimated cost |
| --- | --- |
| A alone | `1 + 5 = 6` |
| B and C | `(1 + 1) + (1 + 2) = 5` |

AO* first marks B and C together. After expansion, suppose B's true remaining cost is three and C's is two. That option now costs seven.

A alone still costs six. AO* can change its marks to A. If A is then confirmed solvable at that cost, the chosen solution costs six.

### A star and AO star {#a-star-and-ao-star}

A* normally finds one cheapest route. AO* finds a cheapest solution structure where several subproblems may all be required. Good lower estimates guide both methods.

AO* can avoid exploring poor alternatives, but shared tasks, cost assumptions, and graph structure need care. It should not be described as simply running A* on each child.

**For 10 to 15 marks:** Define AND and OR, draw alternatives, give steps, work out the cost example, explain backward cost updates, and compare A* with AO*.

Reference for the search steps: [University of Texas AO* algorithm](https://www.cs.utexas.edu/~ear/cs343/AOstarAlgorithm.htm).

## Answer 7 Constraint satisfaction and CROSS plus ROADS {#answer-7-constraint-satisfaction-and-cross-plus-roads}

**Study next:** CSP appears in May 2024 and June 2025. The letter-sum puzzle is from June 2025.

**Question:** What is a constraint satisfaction problem? Solve `CROSS + ROADS = DANGER`.

### Meaning {#meaning-6}

A constraint is a rule that a choice must obey. A **constraint satisfaction problem**, or **CSP**, assigns values while meeting all the rules.

A CSP has three parts:

1. **Variables:** things that need values.
2. **Domains:** allowed values for each variable.
3. **Constraints:** rules about those values.

For a timetable, variables are class times. Domains are available time slots. Constraints stop one teacher from teaching two classes at once.

### General method {#general-method}

Choose a variable and try an allowed value. Check the rules. If no value works, undo the last choice and try another. This is **backtracking**.

Choosing the variable with fewest remaining values can expose a failure early. Checking the remaining choices after each assignment can avoid wasted work.

### Letter-sum problem {#letter-sum-problem}

Each letter stands for one digit. Repeated uses of a letter must keep the same digit. Different letters use different digits. A leading letter cannot be zero.

```text
    C R O S S
  + R O A D S
  -----------
  D A N G E R
```

Variables are C, R, O, S, A, D, N, G, and E. Their domains are 0 to 9. C, R, and D are nonzero.

Let `c1`, `c2`, `c3`, and `c4` be carries from right to left. Each is zero or one.

### Column rules {#column-rules}

```text
2*S          = R + 10*c1
S + D + c1   = E + 10*c2
O + A + c2   = G + 10*c3
R + O + c3   = N + 10*c4
C + R + c4   = A + 10*D
```

The result has six digits while both inputs have five. The final carry must be one, so D=1.

Try values column by column. Reject any repeated digit or failed equation. For example, choosing S fixes R and the first carry. Then D and S fix E and the next carry. Continue checking the other columns.

### Valid assignment {#valid-assignment}

| Letter | C | R | O | S | A | D | N | G | E |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Digit | 9 | 6 | 2 | 3 | 5 | 1 | 8 | 7 | 4 |

This gives:

```text
  96233
+ 62513
-------
 158746
```

Check columns: `3+3=6`, `3+1=4`, `2+5=7`, `6+2=8`, and `9+6=15`. The final five stays in the column and one carries left.

All nine letters have different digits. No leading digit is zero. The addition is correct, so every rule is met.

**For 10 to 15 marks:** Define CSP, explain its three parts and backtracking, write the puzzle rules and carries, give the assignment, and verify every column.
