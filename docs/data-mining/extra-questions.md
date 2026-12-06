---
title: "Extra data mining questions from old papers"
sidebar_label: "Extra old-paper questions"
---

Read these after the main five units. Each was asked once. Their exact topic names are not clearly listed in the supplied syllabus, so they are kept separate.

## Answer 1 Data processing need and forms {#answer-1-data-processing-need-and-forms}

**Asked:** May 2024 Q3b.

**Question:** Define data processing. Explain its need and forms.

### Meaning {#meaning}

**Data processing** turns collected records into useful information. It includes checking, organising, calculating, and showing results.

Daily fee payments are raw records. A checked monthly total is useful information.

People may process data by hand, or software may carry out the steps. Either way, wrong input can lead to a wrong result.

Source: [eStudyHindi: Data processing](https://estudyhindi.com/2023/04/14/data-processing-kya-hai-hindi/).

### Why needed {#why-needed}

Collected records may be incomplete, inconsistent, or difficult to compare. Processing checks, arranges, calculates, and presents them.

It can reduce repeated manual work, support faster reports, and make values easier to search and analyse. Correct rules still matter; a fast wrong calculation is not useful information.

### Main cycle {#main-cycle}

```text
Collection → preparation → input → processing → output → storage
```

Collection gets the needed records. Preparation checks them. Input enters them into the system. Processing applies calculations or rules. Output shows results. Storage keeps them for later use.

These steps may repeat when errors are found or new records arrive.

### Forms by processing method {#forms-by-processing-method}

**Manual processing** uses human work without an electronic calculation system. It can suit very small tasks but is slow for large data.

**Mechanical processing** uses mechanical aids for parts of the work. It offers some help but limited flexibility.

**Electronic processing** uses computers and programs. It can process large volumes quickly with repeatable rules.

This grouping concerns the means used. It is different from the timing grouping below.

### Forms by timing and organisation {#forms-by-timing-and-organisation}

| Form | Meaning | Example |
| --- | --- | --- |
| Batch | Process a collected group together | End-of-day reports |
| Online transaction processing | Handle connected transactions as they occur | Record a shop bill |
| Real-time | Respond within the task's required time limit | A time-critical monitoring task |
| Distributed | Share work across connected systems | Process large data partitions |

Online does not automatically mean every task has a strict real-time deadline. Distributed describes where work runs, not just when it runs.

### Worked example {#worked-example}

Take marks 60, 70, and 80. Check that all are valid. Save them under the correct student. Calculate total 210 and average 70. Show the result and save the report.

If a wrong roll number is used, the arithmetic may be right but the information is still assigned to the wrong person.

### Relation to mining {#relation-to-mining}

Mining often needs processed data, but ordinary processing is broader. Sorting, totalling, and producing reports do not automatically discover a new pattern or model.

**For 10 to 15 marks:** Define data and information, explain the cycle and need, compare both forms of grouping, give the result-sheet example, and link processing to mining.

## Answer 2 Information retrieval systems {#answer-2-information-retrieval-systems}

**Asked:** June 2025 Q8b.

**Question:** Explain types of information retrieval systems.

### Meaning {#meaning-1}

Information retrieval, or **IR**, finds material relevant to a user's query. A search system retrieves documents, pages, or other items and may rank them by estimated relevance.

It is different from predicting a class for a record, though a system may use learning methods to improve ranking.

### Main parts {#main-parts}

```text
Documents → preparation → index
                            |
User query → query processing → matching and ranking → results
```

An index helps find documents without scanning every word of every file for each query. An inverted index maps terms to documents that contain them.

### Retrieval models {#retrieval-models}

**Boolean retrieval** uses conditions such as AND, OR, and NOT. A document either matches the expression or does not under the basic model.

**Vector-space retrieval** represents documents and queries using weighted features, often terms. A similarity score ranks documents.

**Probabilistic retrieval** uses a model or score related to the estimated relevance of documents. Different models make different assumptions.

These are types by retrieval method. They should not be mixed with the content grouping without explanation.

### Types by content {#types-by-content}

| System type | Main material |
| --- | --- |
| Bibliographic | Titles, authors, abstracts, and reference details |
| Full text | Complete document text |
| Web search | Linked web pages and web content |
| Multimedia retrieval | Images, sound, or video |
| Specialised retrieval | Material from one field or collection |

A full-text web system can also use a probabilistic ranking method. So one system may fit both groupings.

### Small example {#small-example}

Documents are D1 “data mining”, D2 “data warehouse”, and D3 “text mining”. The Boolean query `data AND mining` matches D1 only.

A ranked query can use weighted overlap or another score and return partial matches in order. The matching rules should be stated.

### Evaluation {#evaluation}

Precision is the fraction of retrieved items that are relevant. Recall is the fraction of all relevant items that were retrieved.

If five items are returned and three are relevant, precision is `3/5=60 percent`. If eight relevant items exist in the collection, recall is `3/8=37.5 percent`.

Relevance depends on the query and task. More returned documents do not automatically mean a better search.

### Limits {#limits}

Different words can express the same meaning. One word can have several meanings. Spelling, new terms, and incomplete queries can make retrieval difficult.

Clear indexing, suitable ranking, and useful evaluation help, but no single model is best for every collection.

**For 10 to 15 marks:** Define IR, draw the system flow, explain the model types and content types separately, give the query example, and calculate precision and recall.

Reference for the basic Boolean model: [Stanford introduction to information retrieval](https://nlp.stanford.edu/IR-book/html/htmledition/boolean-retrieval-1.html).
