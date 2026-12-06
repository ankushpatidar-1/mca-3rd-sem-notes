---
title: "Unit 2: Deductive, parallel, and distributed databases"
sidebar_label: "Unit 2: Deductive Parallel and Distributed Databases"
---

A deductive database uses facts and rules. A parallel database shares work among workers. A distributed database keeps related data at different sites. This unit covers all three.

## Answer 2.1 Datalog, recursion, and evaluation {#answer-2-1-datalog-recursion-and-evaluation}

**Old question:** M24 3(a). Negation and evaluation are linked syllabus parts.

### Meaning {#meaning}

Datalog is a rule language used to get new facts from stored facts. A deductive database keeps facts and rules. Deduction means finding a result by applying a rule.

A fact says something directly. A rule says how another fact can be found. A query asks for an answer. Basic Datalog has no function terms that build new values without end.

### Worked example {#worked-example}

Suppose a route has these direct links:

```text
A -> B -> C -> D
```

Write the facts and rules:

```text
edge(a,b).
edge(b,c).
edge(c,d).

path(X,Y) :- edge(X,Y).
path(X,Z) :- path(X,Y), edge(Y,Z).
```

`:-` means “is true if”. Capital letters are variables. The first rule says a direct edge is a path. The second joins a known path to one more edge. It uses `path` to find more `path` facts. This is recursion.

### Bottom-up evaluation {#bottom-up-evaluation}

Start with the edge facts. Apply the rules. Keep new results. Repeat until no new result appears.

| Round | New path facts |
| --- | --- |
| 1 | (a,b), (b,c), (c,d) |
| 2 | (a,c), (b,d) |
| 3 | (a,d) |
| 4 | None; stop |

The final set has six pairs. The point at which no new fact is added is called a **fixed point**. The query `path(a,Z)` gives b, c, and d.

Basic positive Datalog over a finite set of values stops because there are only finitely many possible facts, and repeated facts are kept once. Adding arithmetic that creates endless new values needs extra care.

A simple method checks all facts every round. **Semi-naive evaluation** uses the newly added facts to avoid repeating all old work. The rule result stays the same.

### Negation: asking what is absent {#negation-asking-what-is-absent}

Negation means “not”. Suppose every node is known:

```text
missing(X,Y) :- node(X), node(Y), not path(X,Y).
```

First finish `path`. Then find node pairs for which no path exists. Variables in a negative test must have a safe range, supplied here by `node`.

This layer-by-layer use is called **stratified negation**. A negative dependency must point to a lower finished layer. A cycle through negation, such as `p(X) :- node(X), not p(X)`, cannot use this method. [Database System Concepts: stratified negation](https://ivi.fnwi.uva.nl/fcn/teaching/db-web/silberslides/ch5-2.pdf)

Datalog's fixed-point and semi-naive methods are described in [Berkeley's Datalog notes](https://inst.eecs.berkeley.edu/~cs294-260/sp24/2024-02-05-datalog).

### Uses and limits {#uses-and-limits}

Datalog fits family links, travel routes, and rules about access. Rules are often shorter than writing a separate join for every possible path length. Large graphs can still take time and memory. Negation needs a clear meaning and order of evaluation.

**For 10 to 15 marks:** Define fact, rule, query, and recursion. Write the program and all four rounds. Explain the fixed point, semi-naive work, safe negation, uses, and limits.

## Answer 2.2 Parallel and distributed databases with architectures {#answer-2-2-parallel-and-distributed-databases-with-architectures}

**Old question:** M24 3(b). The architecture types are in the syllabus.

### Meaning {#meaning-1}

A **parallel database** shares database work among several processors or workers at the same time. It aims to finish sooner or handle more work.

A **distributed database** keeps related data at different network sites. A distributed DBMS helps these sites work as one logical database.

Bank branches may hold local data while supporting queries across branches.

The ideas can overlap. A system may spread data across sites and run query parts in parallel. Network delays and separate failures need attention.

Source: [eStudyHindi: Parallel databases and architectures](https://estudyhindi.com/2018/08/08/parallel-database-hindi-architecture/); [eStudyHindi: Distributed databases](https://estudyhindi.com/2018/12/25/distributed-database-kya-hai-hindi/).

### Examples {#examples}

A sales table has 12 million rows. Four workers each scan 3 million rows and return local totals. A final worker adds the totals. This is parallel query work.

A bank keeps branch data in Bhopal and Indore. A transfer touches both branches. The sites must agree on the transfer result. This is distributed database work.

### Three parallel architectures {#three-parallel-architectures}

| Type | Memory and storage | Benefit | Cost |
| --- | --- | --- | --- |
| Shared memory | Common memory and disks | Easy common access | Competition for resources |
| Shared disk | Private memory; common disks | Access to common stored data | Locks and cached copies need coordination |
| Shared nothing | Private memory and disks | Can add workers and storage | Moving data needs network messages |

Choose according to data size, query work, and sharing costs.

Source: [eStudyHindi: Parallel databases and architectures](https://estudyhindi.com/2018/08/08/parallel-database-hindi-architecture/).

```text
Shared memory:  CPU1 ---\
                        > Common memory -> Common disks
               CPU2 ---/

Shared disk:   CPU1 + RAM1 ---\
                              > Common disks
               CPU2 + RAM2 ---/

Shared nothing: [CPU1 RAM1 Disk1] <network> [CPU2 RAM2 Disk2]
```

These are the standard database architecture groups. [Database System Concepts: architectures](https://www.db-book.com/slides-dir/PDF-dir/ch20.pdf)

### How to plan the data and work {#how-to-plan-the-data-and-work}

Choose a partition rule, such as branch or customer ID. Place the data so common queries read local parts. Split a large query into jobs. Send each job to the right worker. Combine results and handle workers that fail.

Measure **response time**, the time one request takes, and **throughput**, the number of requests completed in a period. More workers do not always improve both.

**Speedup** compares the same job on more workers. **Scaleup** asks whether a larger system can handle a proportionally larger job in about the same time.

### Main problems {#main-problems}

Uneven data makes one worker do much more work. This is skew. The slowest worker can delay the whole query. Sending many rows over a network also costs time. A central result collector can become too busy. Extra coordination may make small queries slower.

A good design balances data, places linked rows carefully, and avoids sending unnecessary data. Shared-disk systems also need control of copies held in separate memories.

**For 10 to 15 marks:** Define both kinds, compare their aims, draw three architectures, give the sales and bank examples, and explain planning, performance measures, and limits.

## Answer 2.3 Fragmentation, replication, partitioning, and transparency {#answer-2-3-fragmentation-replication-partitioning-and-transparency}

**Old questions:** N23 2(b), 3(b); M24 4(a).

### Meaning {#meaning-2}

Fragmentation splits a table into parts. Replication stores copies of data at more than one site. Partitioning also means dividing data into parts; the word is often used for horizontal row division and parallel data placement.

Suppose the table is:

| ID | Name | City | Fee |
| --- | --- | --- | --- |
| 1 | Asha | Bhopal | 500 |
| 2 | Ravi | Indore | 600 |
| 3 | Neha | Bhopal | 700 |

### Horizontal fragmentation: split rows {#horizontal-fragmentation-split-rows}

The Bhopal fragment has rows 1 and 3. The Indore fragment has row 2. Both fragments keep all columns. Joining the row sets with a union gives the original table.

This suits local branch work. Bhopal staff usually read Bhopal rows without contacting Indore.

### Vertical fragmentation: split columns {#vertical-fragmentation-split-columns}

```text
Personal fragment: ID, Name, City
Fee fragment:      ID, Fee
```

Keep the ID in both. A join on ID rebuilds the original rows. The fee office can read a smaller fragment. Access rules can also limit who reads fee details. Fragmentation itself is not a complete security system.

A mixed design uses both row and column splits.

### Correct fragmentation {#correct-fragmentation}

- **Completeness:** every needed value from the original table is kept.
- **Reconstruction:** the original table can be rebuilt with the right union or join.
- **Disjointness where intended:** row fragments should not overlap in a disjoint design. Vertical fragments normally repeat the join key.

### Data partition rules {#data-partition-rules}

**Range:** IDs 1–1000 go to one worker and 1001–2000 to another. Range searches may read fewer workers, but a busy range can be uneven.

**Hash:** use a function such as `ID mod 2`. Odd and even IDs go to different workers. This can spread equality lookups, but a range query may visit both.

**Round robin:** send each next row to the next worker in turn. Row counts can be balanced, but a key lookup may need to check many workers.

### Replication and comparison {#replication-and-comparison}

| Point | Fragmentation | Replication |
| --- | --- | --- |
| Main action | Split data | Copy data |
| Example | Branch rows at each branch | Product list copied to both branches |
| Main benefit | Less local data to scan | Nearby reads; another copy may survive failure |
| Main cost | Queries may need several fragments | Writes must update or reconcile copies |

A system can copy each fragment. Thus, it can use both methods together. Copies need update rules. Delayed copying may give stale reads. Immediate agreement on writes needs more communication. [Database System Concepts: parallel and distributed storage](https://www.db-book.com/slides-dir/PDF-dir/ch21.pdf)

### Transparency {#transparency}

Location transparency lets a user query a table without naming its physical site. Fragment transparency also hides how the table is split. The DBMS finds and combines the right parts. Hiding these details makes programs simpler, but it does not remove network and join costs.

**For 10 to 15 marks:** Define all terms. Show both splits and how to rebuild them. Explain three partition rules, the comparison table, transparency, benefits, and costs. Select the sections that match the question.

## Answer 2.4 Intra-operator parallelism and pipelining {#answer-2-4-intra-operator-parallelism-and-pipelining}

**Old question:** M24 4(b). Pipelining is linked syllabus support.

### Meaning {#meaning-3}

An operator is one step in a query plan, such as scan, sort, join, or sum. **Intra-operator parallelism** means several workers do parts of the same operator at once.

It differs from inter-operator work, where different operators run at once. One query can use both forms.

```text
Sales parts
   |            |            |
Worker 1     Worker 2     Worker 3
local SUM    local SUM    local SUM
   |            |            |
   +------------+------------+
                |
          Final addition
```

### Worked sum example {#worked-sum-example}

Suppose the query asks for the total sales amount. Rows are split across three workers.

| Worker | Values read | Local sum |
| --- | --- | --- |
| 1 | 10, 20 | 30 |
| 2 | 30, 40 | 70 |
| 3 | 50, 60 | 110 |

The final total is `30 + 70 + 110 = 210`. Each worker performs the same sum operation on different rows. A final addition combines the small results. Sending three sums is cheaper than sending all the original rows.

For average, send each worker's sum and count. Compute total sum divided by total count. Simply averaging local averages is wrong when worker row counts differ.

### Parallel join example {#parallel-join-example}

Suppose Student and Fee must join on student ID. Hash both tables using the same rule. Send rows with the same hash value to the same worker. Each worker joins its two local parts. Then combine the result rows.

If one ID has many matching rows, one worker may get much more work. This skew reduces the benefit. For a very small table, copying it to workers may be cheaper than moving both large inputs.

### Pipelining {#pipelining}

Pipelining passes rows from one operator to the next as they become ready.

```text
Scan -> filter city='Bhopal' -> print selected names
```

The filter can begin before the scan finishes. The print step can begin before all rows are filtered. The system avoids storing the complete intermediate result.

Some operators must gather input first. A full sort generally needs its input before it can produce sorted results. This can break a simple row-by-row pipeline.

### Steps for parallel query evaluation {#steps-for-parallel-query-evaluation}

Read the query. Choose a plan. Split the data and work. Start workers. Move only the data needed for the next step. Combine partial results. Return the final answer.

### Benefits and costs {#benefits-and-costs}

Large scans, joins, and sums can finish sooner. Several disks and CPUs can contribute. However, starting workers, moving rows, and combining results all cost time. Uneven work and slow workers delay completion. A small query may be cheaper with one worker.

**For 10 to 15 marks:** Define the terms. Draw the split-and-combine diagram. Work the sum. Explain average and join handling, pipelining, a blocking operator, steps, benefits, and limits.

## Answer 2.5 Distributed transactions, concurrency, and commit {#answer-2-5-distributed-transactions-concurrency-and-commit}

**Old question:** N23 3(a). Commit protocols are related syllabus support.

### Meaning {#meaning-4}

A transaction is one logical unit of work. A distributed transaction touches data at more than one site. A coordinator manages the overall decision. Participants do local parts.

Suppose a transfer moves 100 from account A at site 1 to account B at site 2. Both changes must succeed together under the chosen atomic transaction model. Debiting A while permanently failing to credit B would leave an incomplete transfer.

### ACID needs {#acid-needs}

| Term | Easy meaning |
| --- | --- |
| Atomicity | The whole transaction succeeds, or its incomplete work is undone |
| Consistency | Correct transaction code keeps the stated data rules |
| Isolation | Concurrent work follows the chosen separation rules |
| Durability | A successful commit is kept despite the failures covered by the system |

Network delays and separate site failures make these needs harder than at one site. Each site has only part of the work. A lost message can leave another site unsure of the result.

### Concurrency control {#concurrency-control}

Concurrency means transactions work during the same period. Without control, two transactions may overwrite each other's changes.

One method is locking. Before changing an account, take a suitable lock. In strict two-phase locking, write locks are kept until commit or abort. The distributed system needs a safe overall locking order and a way to handle deadlocks.

Timestamp methods order conflicting work by a time label. Version methods keep several row versions so reads can use a defined snapshot. The exact isolation guarantees depend on the method and product.

### Two-phase commit: 2PC {#two-phase-commit-2pc}

```text
Phase 1: Coordinator -> PREPARE -> each participant
         Participants -> YES or NO -> coordinator

Phase 2: All YES -> log COMMIT, send COMMIT
         Any NO  -> log ABORT, send ABORT
```

A participant that votes yes must first keep enough durable information to follow the final decision after a crash. It cannot then simply forget the transaction. The coordinator records the final decision durably before announcing it. A restarted participant uses logs and the decision to finish correctly. [Database System Concepts: distributed transaction processing](https://www.db-book.com/Previous-editions/db7/slides-dir/PDF-dir/ch23.pdf)

A prepared participant may have to wait if the decision cannot be learned. This is a blocking problem. Two-phase commit controls agreement about commit. Two-phase locking controls conflicting data access. The names are similar, but the jobs differ.

### Comparison and limits {#comparison-and-limits}

A single-site transaction has one local database manager. A distributed transaction has messages, several logs, and separate failures. It usually needs more coordination and takes longer.

Three-phase commit adds a pre-commit stage under stronger timing and failure assumptions. It is not a general cure for arbitrary network splits. For long business tasks, sagas may be used instead; they give different guarantees.

**For 10 to 15 marks:** Define the roles and ACID. Explain the transfer, concurrency methods, 2PC stages, logs, blocking, single-site comparison, and the difference between 2PC and 2PL.

## Answer 2.6 Distributed deadlock {#answer-2-6-distributed-deadlock}

**Old question:** N23 8(a), a short-note choice. This expanded answer also supports a long question.

### Meaning {#meaning-5}

A deadlock occurs when transactions wait in a cycle and none in that cycle can make progress. A distributed deadlock has waits that involve more than one site.

Each site may look safe when viewed alone. The complete cycle can appear only after the waits from all sites are combined.

### Worked example {#worked-example-1}

Account A is at site 1. Account B is at site 2.

| Step | Transaction T1 | Transaction T2 |
| --- | --- | --- |
| 1 | Locks A | |
| 2 | | Locks B |
| 3 | Requests B; waits | |
| 4 | | Requests A; waits |

T1 cannot finish because T2 holds B. T2 cannot finish because T1 holds A.

A wait-for graph uses one node per transaction. An arrow points from the waiting transaction to the transaction holding the needed resource.

```text
T1 --waits for B--> T2
T2 --waits for A--> T1

Cycle: T1 -> T2 -> T1
```

In the usual database lock-wait model, this cycle shows a deadlock. Do not reverse the arrows.

### Detection methods {#detection-methods}

**Central detection:** each site reports its wait edges to one detector. The detector builds a global graph and checks for cycles. It is simple to explain, but the detector can become busy or fail.

**Hierarchical detection:** local detectors pass information to higher-level detectors. This shares the work but adds levels and messages.

**Distributed detection:** sites exchange wait or probe messages to find cycles without one permanent central detector. Delayed and out-of-date messages must be handled carefully.

### Recovery steps {#recovery-steps}

Choose a victim transaction. Tell all sites involved to abort its work safely. Undo its uncommitted changes using recovery information. Release its locks. Let the other transaction finish. Retry the victim later if the application still needs it.

Choose the victim using rollback cost, work already done, locks held, and how often it has been chosen before. Repeatedly aborting the same transaction can cause starvation: it keeps trying but never finishes.

### Prevention and timeouts {#prevention-and-timeouts}

A common resource order can prevent cycles. For example, all transfers lock accounts in increasing account-ID order. Timestamp policies such as wait-die or wound-wait can also prevent cycles when used correctly.

A timeout aborts a transaction after a long wait. It is simple, but a slow network is not proof of a deadlock. A system can abort useful work by mistake.

### Good points and costs {#good-points-and-costs}

Detection allows flexible lock requests and repairs cycles when they occur. It needs message traffic and reliable transaction identities. Reports from different times can suggest a cycle that no longer exists. The system should check current state before acting where possible.

**For 10 to 15 marks:** Define deadlock. Show the two-site schedule and graph. Explain three detection styles, victim selection, recovery, prevention, timeouts, and starvation. For a short note, keep the definition, graph, and recovery points.
