---
title: "Final revision checklist"
sidebar_label: "Revision checklist"
---

Use the check boxes after you can explain the idea without reading. Practise every unit.

## First pass: repeated topics {#first-pass-repeated-topics}

- [ ] Explain complex data meaning with Person, Student, and Teacher.
- [ ] Tell identity apart from equal values. Explain an OID and reference.
- [ ] Split a table by rows and columns. Show how to rebuild it.
- [ ] Compare fragmentation with replication.
- [ ] Explain long transactions and their resource problems.
- [ ] Explain workflows and draw an order process.
- [ ] Build the k-d tree and trace the range search.
- [ ] Explain spatial relations, including boundary cases.
- [ ] Explain GIS with a small location example.

The two split-table boxes refer to related but separately counted topics. Use [01 Important Topics and Repeated Questions](./important-topics.md) for exact counts.

## Unit 1 {#unit-1}

- [ ] Learn specialization, generalization, aggregation, and association.
- [ ] Draw both database architectures and compare them.
- [ ] Explain persistence with a saved root.
- [ ] Explain old cache copies and a version check.
- [ ] Draw GemStone's simplified parts and explain commit.
- [ ] Explain the Oracle Address type example.

## Unit 2 {#unit-2}

- [ ] Write the two Datalog path rules.
- [ ] Derive 3 direct paths, then 2 longer paths, then 1 final path.
- [ ] Explain fixed point and safe layer-by-layer negation.
- [ ] Draw shared memory, shared disk, and shared nothing.
- [ ] Compare range, hash, and round-robin partitioning.
- [ ] Explain location and fragment transparency.
- [ ] Work local sums 30, 70, 110; final total 210.
- [ ] Explain why local averages need counts.
- [ ] Explain a parallel hash join and pipelining.
- [ ] Explain two-phase commit and its blocking problem.
- [ ] Tell two-phase commit apart from two-phase locking.
- [ ] Draw T1 → T2 → T1 and explain victim rollback.

## Unit 3 {#unit-3}

- [ ] Trace savepoint quantity 10 → 8 → 5 → rollback to 8 → commit.
- [ ] Explain why releasing an inner savepoint is not an outer commit.
- [ ] Compare savepoints, closed nesting, and multilevel work.
- [ ] Draw a saga and compensate completed steps in reverse order.
- [ ] Explain why compensation may leave a fee or history record.
- [ ] Explain dirty read, read committed, snapshot, and serializable.
- [ ] Explain workflow state and safe duplicate requests.
- [ ] Explain the role of a transaction processing monitor.

## Unit 4 {#unit-4}

- [ ] Define Event–Condition–Action.
- [ ] Explain INSERT/UPDATE/DELETE and OLD/NEW.
- [ ] Trace sensor temperatures 35 → 42 → 43 → 38.
- [ ] Explain why 43 does not add a second HIGH in this example.
- [ ] Write the recursive path query. Explain why UNION handles the cycle here.
- [ ] Explain UNDO, REDO, WAL, checkpoint, and CLR.
- [ ] Check the recovery result: A=900 and B=600.
- [ ] Check multilevel seat recovery: 10 → 9 → 8 → 9, preserving T2.
- [ ] Explain lost update and the correct remaining stock of 5.
- [ ] Explain deadline, fresh data, and a missed-deadline rule.

## Unit 5 {#unit-5}

- [ ] Compare storing a BLOB with storing a link to media.
- [ ] Explain color histogram, texture, and shape.
- [ ] Tell a media container apart from a codec.
- [ ] Draw the R-tree and reject the right group in the example.
- [ ] Explain bounding-box candidates and exact shape checks.
- [ ] Draw the k-d tree with X/Y comparisons.
- [ ] Check its range result: (2,3) and (3,2).
- [ ] Explain within, contains, covers, touches, and intersects.
- [ ] Explain vector, raster, layers, buffer, overlay, and spatial join.
- [ ] Work the hospital distances of 5 km and 10 km.
- [ ] Draw the XML tree and browser-to-database path.
- [ ] Explain XPath, XQuery, transactions, and repeated web requests.

## Common mistakes to avoid {#common-mistakes-to-avoid}

| Mistake | Correct idea |
| --- | --- |
| Equal fields mean the same object | Equal values can belong to different OIDs |
| Fragmentation creates copies | It splits data; replication creates copies |
| Savepoint means permanent commit | It is a rollback marker inside work |
| Saga means one fully isolated big transaction | Its steps commit separately; compensation handles later failure |
| 2PC and 2PL do the same job | Commit agreement and conflict control are different |
| A trigger guarantees a real-time deadline | Deadline handling needs more system design |
| Every rectangle match is a shape match | Exact geometry may need another check |
| k-d left child always has smaller X | The active comparison changes by level |
| Longitude/latitude degrees are kilometers | Use an appropriate distance method and units |
| XML syntax proves data is valid | A separate schema/rule check may be needed |

## If time is short {#if-time-is-short}

First cover one strong repeated answer from each unit where available. Unit 4 has several once-asked topics, so study triggers and recovery there. Then finish the repeated list and the remaining once-asked answers. Use the source papers to practise a complete paper with the actual choice rules.

Before writing an answer, underline what the question asks. A comparison needs both sides. An example question needs a clear example. A diagram needs labels. A small subpart needs less detail than a full question.
