---
title: "Unit 4 Language Games and Planning"
sidebar_label: "Unit 4: Language Games and Planning"
---

This unit has three parts. NLP works with human language. Game search chooses moves. Planning chooses actions to reach a goal.

The counts are in [01 Important Topics and Repeated Questions](./important-topics.md).

## Answer 1 Natural language processing and its stages {#answer-1-natural-language-processing-and-its-stages}

**Study first:** NLP or its stages appear in 4 of 5 papers.

**Question:** Define NLP, explain its uses, and give its main stages with examples.

### Meaning {#meaning}

**Natural Language Processing**, or **NLP**, helps computers work with human language, including Hindi and English.

Input may be text or words obtained from speech. Tasks include translation, answering questions, checking spelling, and identifying opinions.

The same word can have different meanings. Nearby words and the situation, called **context**, help choose the intended meaning. NLP can still make mistakes.

Source: [eStudyHindi: Natural language processing](https://estudyhindi.com/2022/07/22/nlp-hindi/).

### Uses {#uses}

NLP is used in translation, search, chat tools, text summaries, spelling tools, and finding opinions in reviews. For example, a support system can read a question and find a related help page.

### Traditional stages {#traditional-stages}

These stages explain different kinds of language work. A real system may combine them.

| Stage | Simple meaning | Example |
| --- | --- | --- |
| Lexical analysis | Split text and study words | Find the words in “Ravi opens a box” |
| Syntactic analysis | Study sentence structure | Find subject and verb |
| Semantic analysis | Work out meaning | Ravi does the opening |
| Discourse integration | Link sentences | “He” may mean Ravi in the next sentence |
| Pragmatic analysis | Use the situation and speaker's aim | “Can you open it?” may request an action |

Source: [eStudyHindi: Natural language processing](https://estudyhindi.com/2022/07/22/nlp-hindi/).

### Word analysis {#word-analysis}

A **token** is a unit such as a word or punctuation mark. Tokenisation splits the input into these units.

Word analysis may also study word parts. For example, “played” contains a verb and a past-tense ending. A word list can help identify possible types and meanings.

### Sentence structure {#sentence-structure}

This is also called parsing. The system checks how words fit together. “The child reads a book” has a noun phrase and a verb phrase. A parse tree shows that structure.

A sentence can have more than one possible structure. “I saw the man with a telescope” can mean I used the telescope, or the man had it.

### Meaning {#meaning-1}

Semantic analysis links the structure to meaning. It identifies actions, people, things, and their roles.

A sentence can be grammatically possible but strange in ordinary meaning. This shows why grammar alone is not enough.

### Sentences together and context {#sentences-together-and-context}

Discourse analysis links details across sentences. Pragmatic analysis uses the wider situation and speaker's aim.

“It's cold here” may be a simple statement. In a certain situation, it may also suggest closing a window.

### Full flow {#full-flow}

```text
Text → words → sentence structure → meaning → links and context → response
```

Errors at an early stage may affect later stages. Real language also has spelling errors, new words, mixed languages, and missing details.

**For 10 to 15 marks:** Define NLP, give uses, explain all five stages with separate examples, draw the flow, and discuss ambiguity and context.

## Answer 2 Context free grammar and parsing {#answer-2-context-free-grammar-and-parsing}

**Study first:** CFG appears in 3 papers. Parsing or syntax appears in 2 papers.

**Question:** Explain CFG and parsing. Make grammars for the two languages asked in old papers.

### CFG meaning {#cfg-meaning}

A **grammar** is a set of rules for making valid strings or sentences. A **context free grammar**, or **CFG**, replaces one nonterminal at a time.

A terminal is a final symbol such as a word, a, or b. A nonterminal stands for a part that still needs expansion. A start symbol marks where we begin.

A CFG is often written as `(N, T, P, S)`: nonterminals, terminals, production rules, and start symbol.

### Simple sentence grammar {#simple-sentence-grammar}

```text
S  → NP VP
NP → Asha | books
VP → V NP
V  → reads
```

A derivation is a sequence of rule uses:

```text
S → NP VP → Asha VP → Asha V NP → Asha reads NP → Asha reads books
```

A parse tree shows these replacements as a tree.

### Top-down parsing {#top-down-parsing}

Start from S. Expand rules until the input words are produced. It goes from the whole sentence idea to its parts.

For “Asha reads books”, first choose `S→NP VP`. Then match NP to Asha and expand VP to the rest.

### Bottom-up parsing {#bottom-up-parsing}

Start from input words. Combine small parts into larger grammar parts until reaching S.

Asha becomes NP. Reads becomes V. Books becomes NP. V and NP form VP. NP and VP then form S.

| Point | Top-down | Bottom-up |
| --- | --- | --- |
| Starts with | Start symbol | Input words |
| Direction | Whole to parts | Parts to whole |
| Main action | Expand rules | Combine or reduce parts |
| Possible difficulty | May try rules that do not fit the input | May build parts not used by a final parse |

### November 2023 grammar {#november-2023-grammar}

The language is `w c reverse(w)`, where w is any string of a and b, including the empty string.

Use:

```text
S → aSa | bSb | c
```

Each outer rule adds the same symbol at both ends. The middle is always c. So the right side mirrors the left.

For `w=ab`, the wanted string is `abcba`:

```text
S → aSa → abSba → abcba
```

For empty w, `S→c`. This base case matters because the paper allows zero a or b symbols.

### December 2024 grammar {#december-2024-grammar}

The language is `a^n b^(2n)` with `n >= 1`. This means N a symbols followed by twice as many b symbols.

Use:

```text
S → aSbb | abb
```

For N=1, `S→abb`. For N=2:

```text
S → aSbb → a(abb)bb → aabbbb
```

Each repeated rule adds one a and two b symbols. The base case already has one a, so the empty string is not generated.

### Important limits {#important-limits}

CFG captures many sentence structures, but meaning and some language rules need more work. A grammar can also be ambiguous, giving more than one parse tree for a string.

**For 10 to 15 marks:** Define the grammar parts, explain both parsing methods, draw or describe a parse, and give the exact requested grammar with derivations and the base case.

## Answer 3 Recursive and augmented transition nets {#answer-3-recursive-and-augmented-transition-nets}

**Study next:** ATN was asked in November 2023. RTN is a related syllabus topic.

**Question:** Explain transition nets, RTN, and ATN with an example.

### Meaning {#meaning-2}

A transition net is a diagram with states and labelled arrows. It describes how a parser can move through a sentence.

A state is a point in the parsing process. An arrow says which word or grammar part can be accepted next. A final state means that part of the structure has been completed.

### Simple network {#simple-network}

For a noun phrase:

```text
Start ──article──> Middle ──noun──> End
```

This accepts “a book” or “the child” if the word lists give the right types. It describes order but gives little meaning by itself.

### Recursive transition net {#recursive-transition-net}

An **RTN** can call another network while following an arrow. This lets one sentence part contain another structured part.

For example, a sentence network can call a noun-phrase network, then a verb-phrase network:

```text
Sentence: Start ──call NP──> Q1 ──call VP──> End
```

After a called network finishes, control returns to the waiting point. This is like a function call. Recursive calls allow nested structures.

### Augmented transition net {#augmented-transition-net}

An **ATN** adds extra tests and actions to this idea. Augmented means “with extra parts”.

It may keep values in registers, check grammar features, and build a parse structure. A register is a named place for a saved parsing value.

### Example {#example}

Consider “The child reads a book”.

1. Read “The child” using the NP network.
2. Save it as the subject.
3. Save whether the subject is singular or plural.
4. Read “reads” as the verb.
5. Check that the subject and verb forms fit.
6. Read “a book” as the object NP.
7. Build a structure with subject, verb, and object.

A present-tense agreement test can reject “The children reads a book”. The plural subject needs “read”, not “reads”. The parser checks the saved subject feature against the verb form.

### Comparison {#comparison}

| Point | Simple net | RTN | ATN |
| --- | --- | --- | --- |
| Ordered word paths | Yes | Yes | Yes |
| Calls sub-networks | Not in the basic form | Yes | Yes |
| Extra tests and saved features | Limited | Not the defining feature | Yes |
| Main result | Accepted pattern | Nested structure | Structure plus feature checks |

### Good points and limits {#good-points-and-limits}

ATNs make parsing rules and tests explicit. They can represent useful grammar knowledge. But a large network may be hard to build and maintain. Several possible paths can require search and backtracking.

**For 10 to 15 marks:** Define nets, draw a simple path, explain subnetwork calls, add ATN tests and registers, give a sentence trace, and compare the three forms.

## Answer 4 Minimax and alpha beta pruning {#answer-4-minimax-and-alpha-beta-pruning}

**Study first:** Minimax appears in 3 papers. Alpha beta appears in 2 papers.

**Question:** Explain minimax game search and alpha beta pruning with an example.

### Meaning {#meaning-3}

Minimax chooses a move in a two-player game. In the basic setting, both players see the game state and have opposite aims. We assume the opponent also chooses good moves.

**MAX** wants a large score. **MIN** wants a small score. Scores are measured from MAX's side.

A game tree shows possible moves. A leaf is a final or depth-limited state. A depth limit stops search before every possible future has been checked.

### Minimax steps {#minimax-steps}

1. Generate possible moves up to a terminal state or depth limit.
2. Give each leaf a score.
3. At a MAX node, take the largest child score.
4. At a MIN node, take the smallest child score.
5. Pass these values up the tree.
6. Choose a root move with the best backed-up value.

### Worked tree {#worked-tree}

```text
             MAX
            /   \
          A       B
         MIN     MIN
        /  \     /  \
       3    5   2    9
```

A gets `min(3,5)=3`. B gets `min(2,9)=2`. The root gets `max(3,2)=3`, so MAX chooses A.

MAX cannot expect five from A because MIN would choose three. It cannot expect nine from B because MIN would choose two.

### Alpha beta idea {#alpha-beta-idea}

Alpha beta avoids checking branches that cannot change the final minimax choice. This is called **pruning**.

- **Alpha** is the best value MAX can already secure along the current search path.
- **Beta** is the best upper limit MIN can already enforce along that path.
- When `alpha >= beta`, the remaining children of that branch need not be checked.

### Pruning on the same tree {#pruning-on-the-same-tree}

Search left to right. A is fully checked and gives three. The root now has alpha three.

At B, the first leaf is two. Since B is a MIN node, its final value can be at most two. MAX already has three from A. So B cannot improve the root's choice. The leaf nine is skipped.

The final choice stays A with value three. Alpha beta saves checks; it does not change the minimax answer for the same tree and leaf scores.

### Useful refinements {#useful-refinements}

Check promising moves first to get earlier cutoffs. Use iterative deepening: try a shallow depth, then a deeper one. Save results for repeated positions when possible. At a depth limit, use an evaluation function to score the position.

An evaluation function is only an estimate. A bad estimate can lead to a bad move. Important events just beyond the depth limit can also be missed.

### Benefits and limits {#benefits-and-limits}

Minimax gives a clear choice against a strong opponent under its game assumptions. But the tree grows quickly with possible moves and depth. Alpha beta can save much work with good move order, but poor order may save little.

**For 10 to 15 marks:** State the assumptions, explain MAX and MIN, give steps, solve the tree, trace the cutoff, and explain benefits and limits.

## Answer 5 Planning goal stacks and the blocks world {#answer-5-planning-goal-stacks-and-the-blocks-world}

**Study next:** Planning appears in November 2022, in two question parts.

**Question:** Explain planning and goal stack planning. Compare planning with problem solving.

### Meaning {#meaning-4}

Planning chooses actions to change the present state into a goal state. An action has **preconditions** and **effects**.

A precondition is something that must already be true. An effect is what changes after the action.

For example, to put A on B, A must be available to move and B must have a clear top.

### Main parts {#main-parts}

A planning system needs a start state, goals, action rules, a way to choose actions, and a way to check the plan. It should also handle subgoals that interfere with each other.

A **subgoal** is a smaller goal needed for the main goal.

### Blocks world {#blocks-world}

The blocks world is a simple planning example. Blocks can be on a table or on other blocks. A robot hand moves one block at a time.

Useful facts include `On(A,B)`, `OnTable(A)`, `Clear(A)`, and `HandEmpty`. Clear means nothing is on top.

Start: A and B are separately on the table and both are clear. The hand is empty. Goal: A on B.

### Actions {#actions}

| Action | Needs | Main changes |
| --- | --- | --- |
| PickUp(A) | A on table, A clear, hand empty | Hold A; remove A-on-table and hand-empty facts |
| Stack(A,B) | Hold A and B clear | Add A-on-B and hand-empty; B is no longer clear |

The plan is `PickUp(A)`, then `Stack(A,B)`.

### Goal stack planning {#goal-stack-planning}

A stack handles the last added item first. Goal stack planning keeps goals, subgoals, and actions on a stack.

1. Put the wanted goal on the stack.
2. If the top goal is already true, remove it.
3. Otherwise choose an action that can make it true.
4. Put that action and its needed conditions on the stack.
5. Work on the conditions first.
6. When they are true, perform the action and update the state.
7. Continue until the goals are met or the plan fails.

For A on B, choose Stack(A,B). It needs Holding(A) and Clear(B). Clear(B) is already true. PickUp(A) makes Holding(A) true. Then Stack(A,B) reaches the goal.

### Nonlinear planning {#nonlinear-planning}

A nonlinear or partial-order plan orders actions only when needed. Independent actions can remain unordered. This gives more freedom than choosing one complete sequence too early.

If one action destroys a fact needed by another, the planner must add a safe order or choose different actions. Simply solving each subgoal separately may not work.

### Planning and problem solving {#planning-and-problem-solving}

Both use a start, actions, and a goal. General search often explores whole states and paths. Planning uses the internal needs and effects of actions to organise the work.

**For 10 to 15 marks:** Define planning and its parts, explain preconditions and effects, give the blocks example and stack steps, then compare linear, partial-order, and general search ideas.
