---
title: "Unit 4: Active and real-time databases"
sidebar_label: "Unit 4: Active and Real Time Databases"
---

An active database can react to an event using rules. A real-time database also cares about deadlines and fresh data. A trigger alone does not guarantee a deadline.

## Answer 4.1 SQL triggers, ECA rules, and a sensor example {#answer-4-1-sql-triggers-eca-rules-and-a-sensor-example}

**Old questions:** N23 5(b), 6(b).

### Meaning {#meaning}

A **trigger** is stored database code that runs automatically for an event, such as inserting, updating, or deleting table rows.

It may record a change or check a condition. We do not call it like an ordinary procedure; the database fires it when the chosen event occurs.

Source: [eStudyHindi: PL/SQL triggers](https://estudyhindi.com/2016/01/09/plsql-trigger-in-hindi/).

An ECA rule has three parts:

| Part | Meaning | Sensor example |
| --- | --- | --- |
| Event | What happened? | A temperature row changed |
| Condition | Is the test true? | Temperature crossed 40 degrees |
| Action | What should run? | Add a HIGH alert |

ECA normally means **Event–Condition–Action**. The syllabus prints “Event Constraint and Action”; learn the standard term and explain its three parts.

### Trigger kinds {#trigger-kinds}

A **row trigger** runs for each affected row. A **statement trigger** runs once for the statement.

Timing is separate: BEFORE runs before an operation, AFTER runs after it, and INSTEAD OF replaces it. Support differs by product. SQLite supports row triggers; the example uses them.

`NEW` gives new row values; `OLD` gives old values. INSERT has NEW; DELETE has OLD; UPDATE has both. See the [SQLite trigger guide](https://www.sqlite.org/lang_createtrigger.html).

Source: [eStudyHindi: PL/SQL triggers](https://estudyhindi.com/2016/01/09/plsql-trigger-in-hindi/).

### Design a set of triggers {#design-a-set-of-triggers}

This is a small SQLite study example. It records threshold changes; it does not control a real machine or promise a response time.

```sql
CREATE TABLE sensor(
  id INTEGER PRIMARY KEY,
  temp REAL NOT NULL
);
CREATE TABLE alert(
  sensor_id INTEGER,
  kind TEXT
);

CREATE TRIGGER hot_on_insert
AFTER INSERT ON sensor
WHEN NEW.temp >= 40
BEGIN
  INSERT INTO alert VALUES (NEW.id, 'HIGH');
END;

CREATE TRIGGER hot_on_update
AFTER UPDATE OF temp ON sensor
WHEN OLD.temp < 40 AND NEW.temp >= 40
BEGIN
  INSERT INTO alert VALUES (NEW.id, 'HIGH');
END;

CREATE TRIGGER cool_on_update
AFTER UPDATE OF temp ON sensor
WHEN OLD.temp >= 40 AND NEW.temp < 40
BEGIN
  INSERT INTO alert VALUES (NEW.id, 'NORMAL');
END;
```

### Trace the actions {#trace-the-actions}

Insert sensor 1 with temperature 35: no alert. Update it to 42: add HIGH. Update it to 43: no second HIGH because it stayed above the limit. Update it to 38: add NORMAL. Inserting a new sensor already at 45 adds HIGH through the first trigger.

The log makes state changes easy to see. Real systems also need measured time, sensor validity checks, and a reliable way to deliver alerts outside the database.

### Transaction and timing rules {#transaction-and-timing-rules}

In this SQLite example, the alert insert is part of the triggering statement's transaction. Rolling back that transaction also rolls back its alert rows. A trigger cannot make an outside email or device action roll back automatically.

Keep trigger work small. A trigger that changes its own source data can start more triggers. Careless rule chains can loop or cause unexpected work. Document their events and conditions.

### Benefits and limits {#benefits-and-limits}

Triggers keep rules close to the stored data and run even when different programs write rows. Yet hidden work can make changes slower and errors harder to trace. Test threshold boundaries and repeated updates.

**For 10 to 15 marks:** Define trigger and ECA. Explain types and OLD/NEW. Write the three rules or their SQL. Trace the values. Discuss transaction effects, timing, benefits, and limits.

## Answer 4.2 Recursive query processing in real-time databases {#answer-4-2-recursive-query-processing-in-real-time-databases}

**Old question:** N23 6(a). For Datalog rules, also read Answer 2.1.

### Meaning {#meaning-1}

A recursive query uses its own result to find more results. It is useful when the number of link levels is not known in advance. Examples include all staff below a manager, all parts inside a machine, and all nodes reachable on a route.

A normal fixed join handles a known number of levels. Recursion can keep going until there is no new linked item. It still needs a safe stopping rule.

### Working parts {#working-parts}

A recursive query usually has a starting part and a repeated part. The start is often called the anchor. The repeated part uses results already found.

```text
Start rows -> Follow one more link -> New rows
                 ^                      |
                 +---- repeat ----------+
Stop when no new row remains.
```

### Worked SQLite example {#worked-sqlite-example}

```sql
CREATE TABLE edge(src TEXT, dst TEXT);
INSERT INTO edge VALUES ('A','B'), ('B','C'), ('C','D');

WITH RECURSIVE reach(node) AS (
  SELECT 'A'
  UNION
  SELECT e.dst
  FROM edge e JOIN reach r ON e.src = r.node
)
SELECT node FROM reach ORDER BY node;
```

The answer is A, B, C, D. A is included because it is the anchor. The query first knows A. It finds B, then C, then D. After that it finds no new node.

This query uses `UNION` to keep each node once. Adding edge D to A does not make it loop forever, because A is already known. `UNION ALL` keeps duplicates and would need another cycle-control method here. If a depth column is added, repeated nodes at new depths are different rows; UNION alone would no longer solve that cycle. [SQLite recursive query guide](https://www.sqlite.org/lang_with.html)

### Why real-time use is harder {#why-real-time-use-is-harder}

A real-time database must care about when the result is ready. A long route graph may create many intermediate rows. A cycle may cause repeated work if the query is poorly designed. Locks, disk reads, and changing links may add delays.

A factory may ask which parts depend on a failed part. The result may be needed within a set time so another task can choose a safe next step. A correct answer that arrives too late may no longer be useful.

### Ways to control the work {#ways-to-control-the-work}

Index the source link column. Avoid duplicate results. Read a defined snapshot so one query has a clear view of the links. Use known bounds on graph size or depth where the task permits them. Measure the worst expected workload, not only a tiny sample.

A depth or time limit can make a query incomplete. The application must label that result as partial. It must not show “all affected parts found” if the search was stopped early.

### Benefits and limits {#benefits-and-limits-1}

One query can handle many link levels. It avoids writing a different query for every path length. However, recursion can use much memory and time. An index and a stopping rule improve control, but they do not by themselves prove a hard deadline will always be met.

**For 10 to 15 marks:** Define recursion. Draw the loop. Explain and trace the SQL. Show cycle handling, uses, timing problems, control methods, and partial-result limits.

## Answer 4.3 Compensation, database recovery, and multilevel recovery {#answer-4-3-compensation-database-recovery-and-multilevel-recovery}

**Old questions:** M24 6(a), N23 8(d). The second asks specifically about multilevel recovery.

### Recovery meaning {#recovery-meaning}

**Database recovery** restores a valid state after failure. Failed transactions, crashes, and lost storage need different steps.

A **backup** is a saved copy. A **log** records changes and transaction decisions. Restoring a backup and applying suitable logs can recover later work.

**UNDO** removes changes that must be rolled back. **REDO** reapplies changes missing from stored pages. A **checkpoint** records recovery progress and helps limit recovery work; it is not simply a full backup.

Extra copies can help keep a service running, but do not replace a recovery plan.

Source: [eStudyHindi: Database recovery](https://estudyhindi.com/2024/07/12/database-recovery-hindi-techniques/).

### Write-ahead logging {#write-ahead-logging}

Write-ahead logging, or WAL, means writing the required log information to durable storage before the affected data page is written. A durable commit needs the required commit information safely kept before success is reported under that durability setting. [PostgreSQL WAL explanation](https://www.postgresql.org/docs/18/wal-intro.html)

### Worked failure example {#worked-failure-example}

Account A starts at 1000 and B at 500. T1 transfers 100 and commits. T2 adds 50 to A but crashes before commit.

```text
Start:                 A=1000, B=500
Committed T1 result:   A=900,  B=600
Uncommitted T2 work:   A=950,  B=600
Required final result: A=900,  B=600
```

Recovery must preserve T1 and remove T2's incomplete effect. The required result does not depend on which changed pages happened to reach disk before the crash.

One common recovery design, ARIES, has analysis, redo, and undo phases. Analysis finds the needed recovery state. Redo repeats necessary logged work, including work of transactions later undone. Undo removes incomplete transaction effects. It writes compensation log records, or CLRs, to record rollback progress. CLRs can be redone but are not undone again. [ARIES original paper](https://db.csail.mit.edu/madden/html/aries.pdf)

Different DBMSs can use other recovery designs. Do not assume every product uses these exact phases.

### Business compensation {#business-compensation}

Compensation is a new transaction that deals with an earlier completed business action. If a hotel booking already committed, canceling the hotel is a compensation. It is different from an ordinary rollback of uncommitted data.

The cancellation may leave a history row or charge a fee. It may fail and need retry or staff help. A saga records the completed steps and runs their compensations in the required reverse dependency order. See Answer 3.2.

A business compensation and an ARIES compensation log record are different things. One is an application action. The other is an internal recovery record.

### Multilevel recovery {#multilevel-recovery}

A database has several levels: business actions, logical record actions, index actions, and page changes. Multilevel recovery uses the meaning of operations at these levels. Lower-level actions may finish while a higher-level task still continues.

```text
Business: reserve a seat
          |
Logical: reduce available seat count
          |
Storage: change record and index pages
```

A later failure may need a logical inverse rather than restoring an old whole page. Lower-level locks can sometimes be replaced by higher-level protection. This improves shared use but requires correct level-aware recovery. [MLR: recovery for multilevel systems](https://static.aminer.org/pdf/PDF/000/599/187/mlr_a_recovery_method_for_multi_level_systems.pdf)

Example: there are 10 seats. T1 reserves one, leaving 9. T2 reserves one, leaving 8. If the model allows T2's valid work to remain while T1 is reversed, T1's inverse adds one seat, leaving 9. Restoring T1's old value of 10 would wrongly erase T2's reservation. This requires suitable logical locks and reservation IDs; arbitrary unlocked updates are unsafe.

### Benefits and limits {#benefits-and-limits-2}

Logs preserve decisions. Checkpoints reduce recovery work. Compensation handles completed business steps. Multilevel methods can allow more concurrent work. All need correct ordering, clear inverse actions, and enough durable information. Backups still matter after storage loss.

**For 10 to 15 marks:** Define recovery, UNDO, REDO, checkpoint, and WAL. Trace the account example. Explain business compensation. Add the levels and seat example for multilevel recovery, with its locking and logging needs.

## Answer 4.4 Query processing and concurrency control in real-time databases {#answer-4-4-query-processing-and-concurrency-control-in-real-time-databases}

**Old question:** M24 6(b). Its wording is general; this answer covers the basic path first, then the Unit 4 real-time needs.

### Query processing meaning {#query-processing-meaning}

Query processing turns a user's request into a result. The DBMS checks the request, chooses a plan, and runs that plan.

```text
SQL -> Check names and types -> Build possible plans
    -> Choose a plan -> Read/update data -> Return result
```

For example, a query asks for the latest temperature of sensor 10. An index on sensor ID can avoid scanning every sensor. If the task needs the newest sample by time, an index that also supports time order may help.

A query optimizer compares possible plans using estimated row counts and costs. A low estimated average cost does not guarantee a hard deadline. A real-time system needs additional timing analysis and resource planning.

### Concurrency control meaning {#concurrency-control-meaning}

Concurrency control keeps overlapping transactions from causing invalid results under the chosen isolation rules. It may use locks, timestamps, versions, or validation checks.

### Lost update example {#lost-update-example}

A stock row starts at 10. T1 reads 10 and plans to sell 2. T2 reads 10 and plans to sell 3. T1 writes 8. T2 then writes 7 from its old read. The first sale is lost. The correct remaining stock is 5.

With a suitable write lock, T2 waits. After T1 commits 8, T2 reads that value and writes 5. Another safe design can validate the row version and retry when the version changed. A properly designed atomic update also avoids this read-then-write mistake.

### Real-time needs {#real-time-needs}

Real-time work has deadlines. Data may also have a freshness limit. For example, a reading may be valid for only 10 seconds. A query that finishes on time but uses a one-hour-old reading can still be unsuitable.

Research on real-time databases treats transaction deadlines and the time validity of data as related scheduling concerns. [Real-time database study](https://www.cse.iitb.ac.in/~krithi/papers/tkde_xiong.pdf)

The system should check the sample time and validity rule. It should schedule important work with a known policy. Earliest-deadline-first prefers the request with the nearest deadline. It is useful under stated assumptions, but locks and resource limits still affect results.

### Main methods and tradeoffs {#main-methods-and-tradeoffs}

Locking prevents unsafe access but may make an urgent transaction wait. Timestamp ordering avoids some waits by rejecting conflicting work, but retries use time. Multiple versions can reduce reader-writer blocking, but an old snapshot may be too stale for the application.

Keep transactions short. Add useful indexes. Limit queue sizes and unnecessary work. Detect conflicts early. State what happens on a missed deadline or stale reading. The application may reject the result or choose a defined fallback.

### Benefits and limits {#benefits-and-limits-3}

Good plans reduce data reads. Concurrency control protects correctness. Timing and freshness checks make results useful at the needed moment. These goals must be designed together. A fast plan alone cannot fix lost updates or make stale sensor data fresh.

**For 10 to 15 marks:** Draw the query path. Work the stock example. Explain locks, timestamps, and versions. Add deadlines, freshness, scheduling, benefits, and limits.
