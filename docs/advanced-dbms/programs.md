---
title: "Small practice program"
sidebar_label: "Practice programs"
---

Download the [complete notes and programs ZIP](./downloads.md) and extract it before running these examples. Some programs also need the files beside the notes.

This program runs the SQLite examples written in the notes and checks the main worked results. It uses Python's built-in `sqlite3` module. It needs no extra package.

Open a terminal in this Programs folder and run:

```bash
python3 practice.py
```

It creates only in-memory SQLite databases. It does not connect to your database files or any server. It does not change the notes.

It checks:

- Savepoint rollback and inner release with a later outer rollback.
- Three sensor triggers, the exact 40-degree boundary, repeated high values, and transaction rollback.
- Recursive SQL on the path, with a cycle, repeated link, and a separate component.
- Datalog path rounds and final facts.
- Horizontal and vertical fragment reconstruction.
- Parallel sum, k-d tree branches and range result, R-tree rectangle search, GIS distances, and histogram counts.
- Arithmetic in the stock, account-recovery, and seat-recovery examples.

The last recovery checks verify arithmetic in teaching examples. They do not implement a crash-recovery engine, a distributed transaction system, or real-time guarantees.

The expected last line is:

```text
All practice checks passed. Oracle and GemStone were not executed.
```

The Oracle SQL in Unit 1 is for reading and exam study. SQLite cannot run Oracle object types. The GemStone case study is a written explanation. Neither server was run here.
