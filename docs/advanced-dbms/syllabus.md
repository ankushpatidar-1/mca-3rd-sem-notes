---
title: "Syllabus and unit map"
sidebar_label: "Syllabus and unit map"
---

**Subject:** Elective III, MCA 305(2), Advanced DBMS. The papers call it Advanced Databases. This map uses your [syllabus PDF, page 5](/downloads/advanced-dbms/Sources/mca-3rd-sem.pdf).

The full answers focus on topics asked in the two available papers. Related syllabus ideas are included where they help explain those answers. This is an exam-priority set, not a full textbook for every syllabus line.

## Unit 1: Object-oriented and object-relational databases {#unit-1-object-oriented-and-object-relational-databases}

| Official syllabus topic | Where to read |
| --- | --- |
| Complex data meaning; specialization, generalization, aggregation, association | Answer 1.1 in [Unit 1 Object Databases](./unit-1.md) |
| Objects, identity, implementation, equality, references | Answer 1.2 |
| Object clustering | Short explanation in 1.2: storing related objects close together |
| Architecture of object and object-relational databases | Answer 1.3 |
| Persistent languages and cache coherence | Answer 1.4 |
| GemStone case study | Answer 1.5 |
| Oracle case study for complex data | Answer 1.6 |
| O2, ObjectStore, SQL3, DB2 | No separate full answer: none is required as the only choice in these papers. N23 2(a) allows a choice, covered with Oracle. |

“SQL3” is the historical name often used in older object-relational syllabus material. No separate SQL3 tutorial is included. “Oracle xxi” is unclear in the syllabus. The notes use general Oracle object-relational ideas and do not invent a product version.

## Unit 2: Deductive, parallel, and distributed databases {#unit-2-deductive-parallel-and-distributed-databases}

| Official syllabus topic | Where to read |
| --- | --- |
| Datalog, recursion, evaluation, recursive queries with negation | Answer 2.1 in [Unit 2 Deductive Parallel and Distributed Databases](./unit-2.md) |
| Parallel and distributed databases; shared memory, shared disk, shared nothing | Answer 2.2 |
| Data partitioning; fragmentation and replication; location and fragment transparency | Answer 2.3 |
| Intra-operator parallelism, pipelining, parallel query evaluation | Answer 2.4 |
| Distributed transaction models, concurrency control, commit protocols | Answer 2.5 |
| Distributed deadlock | Answer 2.6 |
| Parallel database design | Main planning points in 2.2–2.4 |
| Distributed query processing and optimization | Basic data placement, data movement, joins, and work planning in 2.2–2.4; no separate detailed distributed-optimizer answer |

## Unit 3: Advanced transaction processing {#unit-3-advanced-transaction-processing}

| Official syllabus topic | Where to read |
| --- | --- |
| Savepoints, nested and multilevel transactions | Answer 3.1 in [Unit 3 Advanced Transactions](./unit-3.md) |
| Compensating transactions, sagas, long duration transactions | Answer 3.2; more recovery detail in Unit 4, Answer 4.3 |
| Weak consistency levels | Short part of 3.2; learn the difference from delayed replication |
| Transaction workflows and transaction processing monitors | Answer 3.3 |
| Shared disk systems | Architecture and coordination costs in Unit 2, Answer 2.2; no separate transaction-server case study |

## Unit 4: Active and real-time databases {#unit-4-active-and-real-time-databases}

| Official syllabus topic | Where to read |
| --- | --- |
| SQL triggers and ECA rules | Answer 4.1 in [Unit 4 Active and Real Time Databases](./unit-4.md) |
| Recursive query processing | Answer 4.2 |
| Compensation, database recovery, multilevel recovery | Answer 4.3 |
| Query processing and concurrency control | Answer 4.4 |

ECA is normally expanded as **Event–Condition–Action**. The syllabus prints “Event Constraint and Action”. The notes explain the standard meaning in plain words.

## Unit 5: Image, multimedia, and web databases {#unit-5-image-multimedia-and-web-databases}

| Official syllabus topic | Where to read |
| --- | --- |
| Modeling and storage of image and multimedia data | Answer 5.1 in [Unit 5 Multimedia and Web Databases](./unit-5.md) |
| Image features, content-based retrieval, color histogram, texture | Explained within 5.1 |
| Multimedia formats, video model, audio, handwritten data | Basic explanation in 5.1; no separate full answers |
| R-tree and k-d tree | Answers 5.2 and 5.3 |
| Spatial and topological relationships | Answer 5.4 |
| GIS | Answer 5.5 |
| Web database access, web servers, XML databases | Answer 5.6 |
| Quad trees | No full answer: not directly asked in the available papers |
| Oracle and DB2 commercial systems in the web/XML part | No separate product-specific web/XML case study: not directly asked |

The May 2024 paper uses “advanced transaction processing” in the wording of some Unit 5 questions. The notes follow the official syllabus unit for XML, R-tree, and k-d tree.

## How to use this map {#how-to-use-this-map}

Prepare the repeated questions first. Then finish the once-asked topics across all five units. After that, use class material for syllabus parts that have no separate answer here if you have more study time. Old-paper frequency alone cannot remove those topics from the exam syllabus.
