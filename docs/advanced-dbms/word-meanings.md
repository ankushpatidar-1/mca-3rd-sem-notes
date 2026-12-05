---
title: "Easy meanings of exam words"
sidebar_label: "Easy word meanings"
---

Learn the idea in simple words. Keep the exam word when the question uses it.

## General database words {#general-database-words}

| Word | Simple meaning |
| --- | --- |
| DBMS | Software that stores, reads, and changes database data |
| Advanced | Beyond the basic parts |
| Semantics | Meaning of data |
| Model | A plan for showing data and its links |
| Architecture | Main parts of a system and how they connect |
| Attribute / field | A named detail, such as student name |
| Constraint | A rule that valid data must obey |
| Query | A request to find or change data |
| Index | An extra search structure that helps find data |
| Optimize | Choose a plan expected to use less work or time |
| Metadata | Information about data, such as a file's type or size |
| API | Named operations a program can call to use another system |

## Object databases {#object-databases}

| Word | Simple meaning |
| --- | --- |
| Object | One item with data and possibly actions |
| Class / type | A plan for objects or values |
| Instance | One value or object made from a type |
| Method | An action defined for an object type |
| OID | Object identifier: an ID for one stored object |
| Identity | Which exact object it is |
| Equality | Whether chosen values are the same |
| Reference | A link to an object |
| Inheritance | A smaller type shares features of a parent type |
| Specialization | Make smaller types from a general type |
| Generalization | Make a common type from several types |
| Aggregation | A whole-and-parts link |
| Association | A link between things |
| Persistent | Kept after a program stops |
| Root object | A known starting object used to reach other stored objects |
| Cache | A copy held in memory for quick use |
| Stale | Too old for the intended use |
| Coherence | Rules that keep working copies in agreement as required |
| Invalidate | Mark a copy unusable until it is refreshed |
| Object clustering | Storing related objects near each other on disk |
| Repository | The system's stored collection of objects and data |

## Deductive, parallel, and distributed work {#deductive-parallel-and-distributed-work}

| Word | Simple meaning |
| --- | --- |
| Deduction | Getting a result by applying rules |
| Datalog | A language of database facts and rules |
| Recursion | Use a result to find more results of the same kind |
| Evaluation | Running rules or expressions to get results |
| Iteration | One repeated round of work |
| Fixed point | The stage when another round adds no new result |
| Negation | A “not” test |
| Stratified | Split into ordered layers; negative tests use finished lower layers |
| Parallel | Several workers do work at the same time |
| Distributed | Data or work is spread across network sites |
| Partition / fragment | One divided part of the data |
| Replication | Keeping copies at more than one place |
| Transparency | Hiding a storage detail from users or programs |
| Operator | One query step, such as scan or join |
| Intra-operator | Within one query operator |
| Pipelining | Pass results to the next step as they become ready |
| Skew | An uneven share of data or work |
| Throughput | Amount of work completed in a period |
| Response time | Time taken for one request to finish |
| Hash | A function that maps a key to a bucket or worker number |

## Transactions and recovery {#transactions-and-recovery}

| Word | Simple meaning |
| --- | --- |
| Transaction | One logical unit of database work |
| Commit | Accept a transaction's changes as completed |
| Abort / rollback | Stop work and remove its uncommitted changes |
| Savepoint | Named place to which part of a transaction can roll back |
| Nested | One child task inside a parent task |
| Provisional | Not final yet |
| Multilevel | Organized at more than one level of meaning |
| Compensation | New business work to deal with an earlier completed action |
| Saga | Several small committed steps with planned compensation |
| Concurrency | Several tasks make progress during the same period |
| Isolation | Rules about what concurrent transactions can see and affect |
| Consistency | Keeping the stated data rules; context can also refer to agreement of copies |
| Atomicity | A transaction completes as a whole or its incomplete work is undone |
| Durability | Kept safely after successful commit under the system's guarantees |
| Lock | A reservation controlling access to data |
| Deadlock | Tasks wait in a cycle and cannot progress |
| Starvation | A task keeps waiting or retrying without finishing |
| Coordinator | The manager of an overall distributed transaction decision |
| Participant | A site taking part in that transaction |
| 2PC | Two-phase commit: agree on one commit or abort decision |
| 2PL | Two-phase locking: control when locks are taken and released |
| Snapshot | A defined view of data from a point in time |
| Dirty read | Reading a change that has not committed and may roll back |
| Serializable | Results match some one-at-a-time transaction order |
| Workflow | Planned business steps and their success/failure paths |
| Audit trail | A record of what happened and when |
| Idempotent request | Repeating the same request has no extra effect after its first success |
| Log | Stored history used to track changes or recover work |
| UNDO | Remove an unwanted change |
| REDO | Reapply a recorded change when needed |
| WAL | Keep required log information before writing the changed data page |
| Checkpoint | Stored progress information used to reduce recovery work |
| CLR | Compensation log record: internal record of rollback progress |
| Deadline | Latest allowed finishing time |
| Freshness | Whether data is recent enough for its use |
| ECA | Event–Condition–Action: when something happens, test a condition, then act |
| Trigger | Database rule that runs for a stated event |

## Multimedia, maps, and web data {#multimedia-maps-and-web-data}

| Word | Simple meaning |
| --- | --- |
| Multimedia | Images, sound, video, and other rich content |
| BLOB | Binary Large Object: a large set of stored bytes |
| Compression | Use fewer bytes to store data |
| Lossless | The exact original data can be recovered |
| Lossy | Some detail is removed for a smaller size |
| Thumbnail | A small picture used as a preview |
| Feature | A measured detail used to compare media, such as color counts |
| Histogram | Counts of values placed in groups |
| Texture | Surface or image pattern, such as smooth or rough |
| Retrieval | Finding stored data |
| Content-based retrieval | Find media by its features |
| Codec | Method for encoding and decoding a media stream |
| Container | File structure that holds media streams and related data |
| Spatial | About location or space |
| Topology | Shape connections, inside/outside links, and boundary links |
| Geometry | A point, line, shape, or its exact spatial form |
| MBR | Minimum bounding rectangle around an object |
| R-tree | Spatial index that groups bounding rectangles |
| k-d tree | Point tree that splits by different coordinates in turn |
| Pruning | Skip a branch that cannot contain a needed answer |
| GIS | Geographic Information System: tools and data for place-based work |
| Vector data | Points, lines, and polygons |
| Raster data | A grid of cells with values |
| Polygon | A closed area shape |
| Layer | One map data group, such as roads |
| Buffer | An area within a chosen distance of a feature |
| Overlay | Combine map layers to study their shared areas |
| XML | Tagged text with a tree structure |
| XPath | A way to select parts of an XML tree |
| XQuery | A language for querying and building XML-related results |
| Schema | A plan for allowed structure and data types |
| Parameter | A value supplied separately to a prepared query or operation |
