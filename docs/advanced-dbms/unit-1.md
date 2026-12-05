---
title: "Unit 1: Object databases"
sidebar_label: "Unit 1: Object Databases"
---

Read [01 Important Topics and Repeated Questions](./important-topics.md) for the counts. Each answer below is a long-answer study note. Use only the parts needed by your exam question.

## Answer 1.1 Complex data meaning and links {#answer-1-1-complex-data-meaning-and-links}

**Old questions:** N23 2(a), M24 1(a).

### Meaning {#meaning}

Data semantics means **what the data means**. Complex data has many parts and links. A hospital stores patients, doctors, reports, images, and visits. A patient has many reports. A report belongs to a visit. A scan is an image, not just a number.

The database should keep these meanings. It should also keep rules. For example, each visit must belong to a real patient. A flat table alone may repeat many details when we store several linked parts together.

An object-relational model adds rich data types to tables. A type is a plan for a value. An Address type may hold house, city, and PIN code. The system can keep this address as one named part of a patient record.

### Four links to learn {#four-links-to-learn}

| Exam word | Easy meaning | Example |
| --- | --- | --- |
| Specialization | Make smaller types from one general type | Person becomes Student and Teacher |
| Generalization | Find one common type from several types | Car and Bus become Vehicle |
| Aggregation | Treat linked parts as a larger whole | An Order has order lines |
| Association | A link between things | A Teacher teaches a Course |

Specialization and generalization look at the same type tree in opposite ways. A subtype can share fields from its parent. This sharing is called inheritance. A Student can have the name and age of Person, plus a roll number.

Aggregation describes a whole and its parts. The exact life rule depends on the design. Do not assume that deleting any whole must always delete every linked part. State the rule used in your example.

### Small model {#small-model}

```text
               Person
              /      \
         Student    Teacher
             |          |
             +-- Course-+
                  |
                Lessons
```

Student and Teacher are types of Person. Students join courses. Teachers teach courses. A course has lessons. These are different kinds of links, even though a picture may draw each as a line.

### How to build the model {#how-to-build-the-model}

1. List the real things: Person, Course, Lesson.
2. Give each thing its fields, such as name or course title.
3. Give each object a way to be identified.
4. Choose the type links and whole-part links.
5. State rules, such as one lesson belonging to one course in this design.
6. Store the types and links. Add queries for the work users need.

### Good points and limits {#good-points-and-limits}

The model keeps related details together. Types make the design clearer. Shared parent fields reduce repeated design work. Rules can stop wrong links.

There are costs too. Many nested parts can make queries harder. Type changes may affect old data and programs. A clear model matters more than using many object features.

**For 10 to 15 marks:** Define semantics. Explain the four links with examples. Draw the model. Describe the design steps, rules, benefits, and limits. For N23 2(a), add the Oracle case study in Answer 1.6.

## Answer 1.2 Objects, object identity, equality, and references {#answer-1-2-objects-object-identity-equality-and-references}

**Old questions:** M24 1(b), N23 8(c).

### Meaning {#meaning-1}

An object keeps data about one thing. It can also have methods. A method is a named action, such as `changeAddress` for a customer.

Object identity tells us **which exact object it is**. A system can give a stored object an object identifier, or OID. Its OID should stay the same while that object exists, even when its name or address changes.

```text
OID 501: Student(name='Ravi', marks=80)
OID 502: Student(name='Ravi', marks=80)
```

The values look the same. The objects are still different because their OIDs differ. Now change the marks of object 501 to 85. It is still object 501.

### Identity and value equality {#identity-and-value-equality}

| Check | Question being asked | Result for the two students above |
| --- | --- | --- |
| Identity | Are these the same stored object? | No |
| Value equality | Are the chosen values equal? | Yes, before the marks change |

A system or a class can define value equality in different ways. It may compare every field, or only selected fields. Explain which fields you compare. Do not use equality and identity as if they always mean the same thing.

A roll number is a value used by the college. An OID is the database's object identity. Some products allow key-based identity, but a user-entered name alone is a poor stable identity.

### How identity can be stored {#how-identity-can-be-stored}

One design uses an object table inside the DBMS:

```text
Object identifier   Current disk place
501                 Page 20, slot 3
502                 Page 31, slot 1
```

A reference stores the identifier. The DBMS follows the table to find the data. If object 501 moves to another page, the DBMS changes the place entry. Other objects can still refer to 501.

A simple raw memory address is unsafe as a long-term disk reference. The object may move, and a new program run can use different memory places. A stable ID with a lookup table avoids that problem. Some systems speed access by changing stored IDs into memory links while objects are loaded. They must still preserve stable identity on disk.

### Object reference {#object-reference}

A reference is a link to an object.

```text
Course 900 --teacher reference--> Teacher 601
```

Many courses can refer to the same teacher. Changing the teacher's address changes that teacher object. We do not need to copy the address into every course.

If the target is removed, the system must deal with the broken link. It may reject the delete, clear the reference, or use another stated rule.

### Benefits and limits {#benefits-and-limits}

Identity supports sharing and linked objects. Stable references help when values change. However, following many references can require many disk reads. Related objects may be stored close together to reduce this work. This storage grouping is called object clustering; here it means disk placement.

**For 10 to 15 marks:** Define object and OID. Compare identity with value equality. Draw the ID table and reference link. Explain moving objects, broken references, benefits, and limits.

## Answer 1.3 Object-oriented and object-relational databases {#answer-1-3-object-oriented-and-object-relational-databases}

**Old questions:** N23 1(a), 1(b).

### Meaning {#meaning-2}

An object-oriented database, or OODB, stores data as objects. Objects can have identity, fields, methods, and links to other objects. It aims to keep the program's object model in stored data.

An object-relational database, or ORDB, starts with tables and SQL. It adds features such as user-defined types and collections. A collection holds several values. The exact object features differ between products.

### Main comparison {#main-comparison}

| Point | Object-oriented database | Object-relational database |
| --- | --- | --- |
| Main view | Objects and their links | Tables with added types |
| Access | Often language APIs and object links; query support varies | Mainly SQL, plus program APIs |
| Identity | Usually a central object feature | Rows use keys; some object rows also have object IDs |
| Data actions | Methods belong to object classes | SQL plus functions or type methods where supported |
| Existing table tools | May need special support | Often works with normal SQL tools |
| Good fit | Closely linked program objects | Table data that also needs complex types |

Both can store complex data. Both need correct transactions, access control, indexes, and recovery. Neither model is automatically faster for all jobs.

### Architecture: object database {#architecture-object-database}

Architecture means the main parts and how they work together.

```text
Object program
     |
Language/API layer
     |
Object manager and object cache
     |
Transaction, lock, and recovery parts
     |
Stored objects, indexes, and log
```

The program asks for an object. The object manager finds it by identity. A cache keeps a working copy in memory. The transaction part checks whether changes can safely be saved. The log helps recovery after a failure. Some products divide these parts between client and server.

### Architecture: object-relational database {#architecture-object-relational-database}

```text
Program or SQL tool
        |
SQL reader and type checker
        |
Query planner and query runner
        |
Table/index access + transaction control
        |
Tables, complex values, and log
```

The SQL reader checks the statement. The type checker checks the values. The planner chooses how to find rows. The runner performs the plan. Locks or row versions protect work done by different users.

### Example {#example}

A design program may store a Machine linked to thousands of Parts. Direct object links can suit this work. A college office may already have Student and Fee tables. It may add an Address type and keep its existing SQL reports. An ORDB can suit that need.

### Good points and limits {#good-points-and-limits-1}

An OODB can reduce the work of changing program objects into table rows and back. It can keep complex object graphs naturally. However, tools and query languages vary, and moving to another product may take effort.

An ORDB keeps familiar SQL and adds richer types. It can support old table data and new types together. However, complex type design and joins can still be hard. Some object code must still be mapped to database types.

**For 10 to 15 marks:** Define both models. Draw both architectures. Compare at least six points. Explain the example, shared features, good points, and limits. Answer 1(a) can be shorter; 1(b) needs more architecture detail.

## Answer 1.4 Persistent programming languages and cache coherence {#answer-1-4-persistent-programming-languages-and-cache-coherence}

**Old question:** M24 2(a), which asks both parts.

### Persistent programming languages {#persistent-programming-languages}

Persistent means **kept after the program stops**. A runtime is the part of a system that runs the program. Most ordinary local variables vanish when a program ends. A persistent language or its runtime offers ways to keep selected values or objects for later use.

The language should make stored objects easy to use from the program. Persistence by reachability is one method: start with saved root objects, then keep the objects reached through their links. A root is a known starting object.

```text
Saved root -> College -> Courses -> Students
```

A temporary calculation that is not linked to a saved root need not become permanent. Exact rules depend on the system.

### Steps in an example {#steps-in-an-example}

A program creates a College object. It adds a Course and Student objects. It links the college to a saved root. It commits the transaction. After the program is opened again, it finds the root and follows the links to the same stored data.

The runtime must handle identity, disk storage, loading, and errors. It also needs rules for changing object classes over time. Saving an object does not remove the need for a correct transaction.

### Cache coherence {#cache-coherence}

A cache is a memory copy kept for quick use. Coherence means keeping copies under the system's rules, so a client does not silently overwrite a newer change using an old copy.

```text
Client A cache: Fee = 500
Client B cache: Fee = 500
Server record: Fee = 500
```

A changes the fee to 600 and commits. B may still hold 500. If B later writes from this old copy, the system must handle the conflict.

### Ways to manage copies {#ways-to-manage-copies}

| Method | What happens |
| --- | --- |
| Invalidation | Mark an old copy unusable; reload before use |
| Update message | Send the new value to clients that need it |
| Version check | Check whether the stored version changed before accepting a write |
| Locking | Reserve access to prevent unsafe overlapping writes |

For example, B reads version 7. A commits version 8. B tries to save a change based on version 7. A version check rejects B's unsafe update. B reloads the latest data and tries again if the action is still valid.

A transaction may intentionally keep an older snapshot, meaning a view from one point in time. That can be correct. Coherence does not mean every working copy must always show the newest committed value at every moment.

### Benefits and limits {#benefits-and-limits-1}

Persistence reduces manual loading and saving code. Caches reduce slow disk and network reads. Yet checks and messages use time. Large cached objects use memory. Reloads can slow work, while weak checks can allow lost changes.

Persistent storage and cache coherence solve different parts of one job: keep objects across runs, and control the copies used during a run.

**For 10 to 15 marks:** Give both meanings. Draw the saved-root chain and two-cache example. Explain saving steps and four coherence methods. Discuss stale copies, version conflicts, benefits, and costs.

## Answer 1.5 GemStone case study {#answer-1-5-gemstone-case-study}

**Old question:** M24 2(b).

### What GemStone is {#what-gemstone-is}

GemStone/S is an object database and application system based on Smalltalk. It uses the Smalltalk object model for business objects. It is a useful case study of an object-oriented database. [GemTalk product description](https://gemtalksystems.com/products/gs64/)

In this answer, a case study means explaining how one real system meets database needs. Use a small college example to connect the system's parts. GemStone is not mainly a relational table server just because the question mentions both database models.

### Main parts {#main-parts}

```text
Smalltalk application / client
             |
        Gem session
             |
     Shared page cache
             |
 Stone repository monitor
             |
Repository disk files + transaction logs
```

This is a simplified view. A Gem runs a user's session and work. The Stone manages the repository. The repository holds saved objects. A shared page cache helps sessions reuse pages in memory. Logs keep details of committed changes. The official system guide describes these caches, the Stone, Gems, and repository storage. [GemStone system guide](https://downloads.gemtalksystems.com/docs/GemStone64/3.3.x/GS64-SysAdminGuide-3.3.pdf)

### College example {#college-example}

Suppose the college stores a Course object. The course refers to Student objects and a Teacher object. Two courses can refer to the same teacher. The teacher does not need to be copied into each course.

A saved root gives the program a starting point. The program follows object links from that root. It can call methods to perform actions, such as adding a student to a course. The object model keeps these fields and actions close to each other.

### How a change works {#how-a-change-works}

1. The user opens a session.
2. The program reads the needed course and students.
3. It starts or works within a transaction.
4. It changes the course's student list.
5. It requests commit.
6. The system checks for conflicting changes. A successful commit makes the change part of the stored database.
7. If the change cannot be committed, the application handles the failure and may read fresh data before trying again.

A failed commit must not be treated as success. For example, two staff members may both try to use the last free seat. The application must check the seat rule with the transaction result.

### How it handles complex data {#how-it-handles-complex-data}

Objects keep structured data. References keep shared links. Classes describe object types and methods. Persistent storage keeps objects beyond a single program run. Transactions control saved changes. Caching can reduce repeated reads.

### Good points and limits {#good-points-and-limits-2}

GemStone fits programs that use many linked Smalltalk objects. The application can work with its object model directly. Shared objects can be reused by many saved structures.

The team must know its object tools and transaction rules. Class changes need care with existing objects. Conflict retries and cache use need planning. For a team that mainly needs table reports, a SQL-based design may be easier.

**For 10 to 15 marks:** Name the product and its model. Draw the simplified parts. Explain the college objects, references, commit steps, complex-data support, benefits, and limits. Version numbers are not needed.

## Answer 1.6 Oracle object-relational case study {#answer-1-6-oracle-object-relational-case-study}

**Old question:** N23 2(a), which allows SQL3, Oracle, or DB2. This answer chooses Oracle.

### Purpose {#purpose}

An object-relational system keeps tables and SQL while adding types for richer data. Oracle supports object types, object tables, references, collections, methods, and type inheritance. [Oracle object-model guide](https://docs.oracle.com/en/database/oracle/oracle-database/19/adobj/key-features-object-relational-model.html)

The paper and syllabus write “Oracle XXI/xxi”. That wording does not give a clear product version. This answer explains the general object-relational model. It does not assume a version named XXI.

### Problem to solve {#problem-to-solve}

A college needs students with addresses. A student may also have several phone numbers. Normal strings and numbers are useful, but the address itself has a clear inner structure. We want one Address type that can be reused.

```text
Student row
  |-- student_id
  |-- name
  |-- address -> city, PIN code
  +-- other fields
```

### Small Oracle SQL example {#small-oracle-sql-example}

This is Oracle SQL, not SQLite SQL. It is a study example and has not been run on an Oracle server here.

```sql
CREATE TYPE address_t AS OBJECT (
  city VARCHAR2(40),
  pin  VARCHAR2(6)
);
/
CREATE TABLE student (
  student_id NUMBER PRIMARY KEY,
  name VARCHAR2(40),
  address address_t
);
INSERT INTO student VALUES (
  1, 'Asha', address_t('Bhopal', '462001')
);
SELECT s.name, s.address.city
FROM student s;
```

The expected row is Asha and Bhopal. The address value has two named fields. Keeping the PIN as text preserves codes that might begin with zero. The primary key identifies the student row in this example.

### More ways to keep meaning {#more-ways-to-keep-meaning}

A collection type can hold several phone numbers. A type method can define a useful action or calculation. A parent type can hold shared Person fields. Student and Teacher subtypes can add their own fields.

An object table can store row objects with object identity. A reference can point to a row object. A normal table with an object-valued column, such as the table above, is a different storage choice. Do not assume every object-valued field has its own independent row OID.

### Main working path {#main-working-path}

The application sends SQL. The server checks names and types. The query planner chooses access methods. The runner reads tables and nested values. Transaction control protects changes. Storage and recovery parts keep committed data safe under their stated rules.

### Benefits and limits {#benefits-and-limits-2}

The college can keep SQL reports and add richer types. A shared type gives a common address design. Nested fields can make the model closer to the real data.

However, users must learn the added syntax. Altering a shared type may affect many tables and programs. Deeply nested data can make queries difficult. Types also need checks; an address type alone does not prove that a city or PIN is correct.

**For 10 to 15 marks:** State the complex-data problem. Explain the features. Draw the row. Show and explain the SQL. Describe the working path, benefits, and limits. Link the case to Answer 1.1 when asked about data meaning.
