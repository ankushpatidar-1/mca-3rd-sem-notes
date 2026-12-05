---
title: "Unit 3: Advanced transactions"
sidebar_label: "Unit 3: Advanced Transactions"
---

A normal short transaction may finish in a small part of a second. A business task can take hours or days. This unit explains how to manage smaller steps, failures, and long work.

## Answer 3.1 Savepoints, nested transactions, and multilevel transactions {#answer-3-1-savepoints-nested-transactions-and-multilevel-transactions}

**Old question:** N23 4(a), mainly about savepoints. Nested and multilevel transactions are linked syllabus topics.

### Savepoint meaning {#savepoint-meaning}

A savepoint is a named place inside a transaction. It lets the program undo later work without undoing every earlier step. It is useful when a large task has a part that can be corrected or tried again.

A savepoint is not a final commit or an independent backup. Earlier work is still part of the open transaction. A later full rollback can undo it.

### Worked SQLite example {#worked-sqlite-example}

```sql
CREATE TABLE item(id INTEGER PRIMARY KEY, qty INTEGER);
INSERT INTO item VALUES (1, 10);
BEGIN;
UPDATE item SET qty = qty - 2 WHERE id = 1;
SAVEPOINT after_first;
UPDATE item SET qty = qty - 3 WHERE id = 1;
ROLLBACK TO after_first;
RELEASE after_first;
COMMIT;
SELECT qty FROM item WHERE id = 1;
```

The quantity starts at 10. The first update makes it 8. The savepoint is placed there. The next update makes it 5. Rolling back to the savepoint brings it back to 8. The final commit saves 8.

In SQLite, `ROLLBACK TO` leaves the named savepoint active. `RELEASE` removes it. Releasing this inner savepoint does not commit the outer transaction. [SQLite savepoint rules](https://www.sqlite.org/lang_savepoint.html)

```text
BEGIN -> 10 to 8 -> SAVEPOINT -> 8 to 5
                           ^          |
                           +-- undo --+
                             final 8
```

### How savepoints help {#how-savepoints-help}

They preserve useful earlier work during a partial failure. They can reduce the need to repeat a large task. The program still needs to check business rules after a partial rollback. For example, undoing a charge while keeping the matching order may leave an invalid order unless the program fixes the pair.

Long open transactions can still hold locks or old versions. Savepoints alone do not solve long waiting or all crash recovery problems.

### Nested transactions {#nested-transactions}

A nested transaction has child transactions inside a parent.

```text
Order parent
  |-- Check stock child
  |-- Make payment child
  +-- Set delivery child
```

In closed nesting, a child's success is provisional. It depends on the parent's final success. If the parent aborts, its children's changes are undone too. A failed child may be retried without aborting the parent, if the model and task permit it.

A savepoint can support similar partial rollback in one transaction. It does not by itself provide a complete nested transaction system with separate concurrent children.

### Multilevel transactions {#multilevel-transactions}

Multilevel transactions organize work by levels of meaning. A high-level “reserve seat” operation may use record changes and page operations below it. A finished lower-level action can sometimes release low-level resources while higher-level rules still protect the logical task.

If later work fails, recovery may need a logical inverse, such as releasing a seat reservation. It must preserve valid changes by other transactions. Correct use needs level-aware locks, logs, and undo rules.

### Comparison {#comparison}

A savepoint is a rollback marker. Closed nesting is a parent-child transaction model. Multilevel work separates logical actions from lower storage actions. All three need clear success and failure rules.

**For 10 to 15 marks:** Define savepoint. Trace every quantity in the SQL. Draw the timeline. Explain benefits and limits. Add the parent-child diagram and multilevel comparison when the question asks advanced models.

## Answer 3.2 Long duration transactions, sagas, and weak consistency {#answer-3-2-long-duration-transactions-sagas-and-weak-consistency}

**Old questions:** N23 4(a), 4(b); M24 5(a). Saga and consistency levels are linked syllabus support.

### Meaning and example {#meaning-and-example}

A long duration transaction lasts much longer than a normal database update. It may include people, outside services, or several business steps. Examples are travel booking, loan approval, and a design project.

A travel task may reserve a flight, book a hotel, and arrange a car. The full task may take minutes or hours. Holding every database lock for that whole time would make other users wait.

### Main problems {#main-problems}

- Locks may block other users for a long time.
- Logs and old row versions may grow.
- A late failure can waste much work.
- Outside services may respond slowly or fail.
- A person may change a choice after some steps succeed.
- Different sites may see partly completed business work.

A savepoint helps partial rollback within an open transaction. It does not make that long open transaction free of resource costs.

### Short and long work {#short-and-long-work}

| Point | Short transaction | Long business task |
| --- | --- | --- |
| Duration | Usually brief | May take minutes, hours, or days |
| Locks | Often practical until commit | Long locks may be costly |
| Failure | Retry a small unit | May need restart from a saved stage |
| Outside effects | Often limited | Bookings, messages, or human actions |
| Recovery | Database rollback may be enough | May need business compensation |

### Saga method {#saga-method}

A saga breaks the task into small committed transactions. Each completed step has a planned compensation when possible. Compensation is a new business action that deals with a completed step.

```text
T1: reserve flight -> T2: book hotel -> T3: book car
                                      |
                                  car fails
                                      |
Recovery order: C2 cancel hotel -> C1 cancel flight
```

Read the recovery order as C2 followed by C1. T3 failed without a completed car booking, so it needs no completed-booking compensation in this example.

The original saga model uses smaller transactions and compensating actions to handle long work. It permits other transactions between those steps. [Garcia-Molina and Salem: Sagas](https://www.cs.princeton.edu/techreports/1987/070.pdf)

A cancellation may have a fee. It does not turn time backwards or erase every outside effect. A compensation can fail too. Keep task IDs, progress, and retries. Use the same request ID to avoid charging twice when a message is retried.

### Weak levels of consistency {#weak-levels-of-consistency}

A system may choose less isolation to reduce waiting. Read uncommitted may allow dirty reads, meaning reading work that later rolls back. Read committed prevents dirty reads but may show different committed values on later reads. Repeatable read and serializable add stronger rules; exact product behavior varies.

Serializable aims for results equivalent to some one-at-a-time transaction order. Snapshot isolation gives a stable view but is not always serializable. These isolation levels concern concurrent transactions. They are different from delayed replication, where copies may take time to agree. See the isolation definitions and product differences in the [PostgreSQL isolation guide](https://www.postgresql.org/docs/18/transaction-iso.html).

### Good strategy {#good-strategy}

Keep each database step short. Record the business stage. Use a saga when its weaker whole-task guarantees fit. Set time limits and retry rules. Ask for manual help when a business action cannot be undone safely.

**For 10 to 15 marks:** Define long work. Compare it with short work. Explain resource problems, a saga with reverse compensation order, recovery limits, isolation levels, and design steps.

## Answer 3.3 Transaction workflows and transaction processing monitors {#answer-3-3-transaction-workflows-and-transaction-processing-monitors}

**Old questions:** N23 5(a), M24 5(b). Monitors are linked syllabus support.

### Meaning {#meaning}

A workflow is the planned order of steps in a business task. It says who performs each step, when a step can start, and what happens after success or failure.

A transaction workflow uses database transactions for its steps. The complete workflow may contain many separate commits. Do not assume that the whole workflow is one long ACID transaction.

### Order example {#order-example}

```text
Receive order
      |
Check stock ---- not available -> Tell customer
      |
Reserve stock
      |
Take payment ---- fails -> Release stock
      |
Plan delivery
      |
Mark order ready
```

The payment step starts only after stock is reserved. A failed payment starts a release-stock step. Each stage has a clear outcome.

A simple stored record can hold:

```text
Order ID: 101
State: PAYMENT_PENDING
Stock reservation: R55
Payment request ID: P101
Last completed step: RESERVE_STOCK
```

This record helps the program resume after a restart. It should change together with the database work it describes whenever the design can do so.

### Main workflow parts {#main-workflow-parts}

| Part | Easy meaning |
| --- | --- |
| Task | One piece of work |
| Role | Who may do the task |
| Dependency | A step must wait for another step |
| Branch | Choose a path from a condition |
| Parallel steps | Independent tasks can run at the same time |
| State | The current stage |
| Failure rule | Retry, cancel, compensate, or ask for help |

### Working steps {#working-steps}

First define the tasks and their input. Set their order and conditions. State which tasks are small transactions. Record a new state after success. If a step fails, follow its failure rule. Keep an audit trail: a record of what happened and when.

Messages may be delivered more than once. Make repeated requests safe. For example, the payment service should use P101 to recognize the same payment request. It should not create a fresh charge on every retry.

Human steps need time limits and clear owners. If a manager is away, the workflow should show the pending step rather than silently mark it complete.

### Transaction processing monitor {#transaction-processing-monitor}

A transaction processing monitor manages many transaction requests between clients and services. It can route requests, manage a pool of service workers or connections, check access, and help coordinate transaction work. Some monitors support distributed transaction protocols through a transaction manager.

A workflow engine manages the business steps. A transaction monitor manages the running of transaction requests. A real system may use both.

### Benefits and limits {#benefits-and-limits}

A clear workflow shows progress. Failures are easier to locate. Task rules can be changed in one planned place. Independent tasks may run together. A monitor can share workers and connections across many users.

The design still needs correct state changes and recovery. Too many tiny steps can add messages and delays. A badly designed retry can repeat a payment. A workflow cannot undo a physical delivery merely by changing a status field.

**For 10 to 15 marks:** Define workflow. Draw the order example. Explain its state record, main parts, failure and retry rules, monitor role, benefits, and limits.
