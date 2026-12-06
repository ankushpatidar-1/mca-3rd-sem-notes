---
title: "Unit 1 Data Mining Basics"
sidebar_label: "Unit 1: Data Mining Basics"
---

Start with the meaning of data mining. Then learn its tasks, issues, data types, and outliers. The counts are in [01 Important Topics and Repeated Questions](./important-topics.md).

## Answer 1 Data mining knowledge discovery and its need {#answer-1-data-mining-knowledge-discovery-and-its-need}

**Study first:** Mining meaning or need appears in 4 papers. KDD steps also appear in 4 papers.

**Question:** Define data mining and knowledge discovery. Explain the steps, need, and importance.

### Meaning {#meaning}

**Data mining** looks through data to find useful patterns and models. A **pattern** is a repeated structure or relation. A **model** describes a pattern or predicts an answer.

A shop may study bills to find items often bought together. The result can help plan stock.

**Knowledge Discovery in Databases**, or **KDD**, is the wider process: prepare data, mine it, check results, and present useful knowledge. Data mining is one step within it.

Finding a small set of records is not enough. The aim is a pattern that helps answer a real question.

Source: [eStudyHindi: Data mining](https://estudyhindi.com/2015/10/04/data-mining-in-hindi/).

### Why it became important {#why-it-became-important}

Earlier systems mainly stored records and answered fixed queries. Database systems made storage and retrieval easier. Warehouses then joined historical data for analysis.

As data grew, people could not inspect every record by hand. Businesses and researchers needed methods to find patterns, compare groups, and predict outcomes.

More computing power, better storage, and learning methods helped make mining practical. This is the link between database growth and mining.

### KDD steps {#kdd-steps}

```text
Cleaning → Integration → Selection → Transformation
         → Data mining → Pattern evaluation → Presentation
```

1. **Cleaning:** handle missing, wrong, repeated, or noisy values.
2. **Integration:** combine suitable data from different sources.
3. **Selection:** choose the records and fields needed for the task.
4. **Transformation:** change data into a suitable form, such as totals or scaled values.
5. **Mining:** apply a method to find patterns or build a model.
6. **Evaluation:** check whether the result is useful, valid, and interesting.
7. **Presentation:** explain it through rules, tables, charts, or reports.

The process can repeat. A weak result may show that the data or task needs to change. Goal setting should guide the whole process.

### Worked example {#worked-example}

A shop wants to study combined purchases. Remove repeated bills, join item names with categories, select recent valid bills, and turn each bill into a basket.

Use an association method to find frequent item combinations. Check support and confidence. Present useful rules to the shop manager.

A rule found in old bills is not proof that buying one item causes another purchase. It needs sensible interpretation.

### Benefits and limits {#benefits-and-limits}

Mining can support planning, fault finding, grouping, and prediction. It can reveal patterns hidden among many records.

But wrong data or a poor task can give weak results. Some patterns happen by chance. A useful system needs evaluation, suitable data, and clear explanation.

**For 10 to 15 marks:** Define mining and KDD, explain their difference, draw the flow, explain all seven steps, give the shop example, and discuss need and limits.

## Answer 2 Data mining tasks or functionalities {#answer-2-data-mining-tasks-or-functionalities}

**Study first:** Directly asked in 3 of 6 papers.

**Question:** Explain the main data mining tasks with examples.

### Meaning {#meaning-1}

A functionality is a task the mining system performs. Different questions need different tasks. Predicting a class is different from finding groups without class labels.

### Concept and class description {#concept-and-class-description}

This describes the main features of a chosen group. For example, summarise the courses, average marks, and study patterns of high-scoring students.

**Characterization** describes one target group. **Comparison**, also called discrimination in this setting, compares it with another group. Unit 3 gives the full answer.

### Association analysis {#association-analysis}

Association finds items or properties that occur together. A shop may find that bread and milk occur together in many baskets.

A rule is written `X → Y`. Its meaning concerns co-occurrence in the data. It is not automatically a cause-and-effect claim.

### Classification {#classification}

Classification predicts a known class using labelled examples. An email model may predict spam or not spam. A student model may predict pass or fail.

The training data give class labels. New examples receive predicted labels.

### Prediction {#prediction}

In many data-mining exam texts, prediction here means predicting a numeric value. For example, estimate next month's sales.

In wider usage, prediction can also include class predictions. State the meaning used when comparing it with classification.

### Clustering {#clustering}

Clustering groups similar examples without supplied group labels. Customers may be grouped by buying patterns.

The method discovers groups rather than learns already named classes. A person still needs to check whether the groups are useful.

### Outlier analysis {#outlier-analysis}

An outlier differs strongly from the usual pattern. A very unusual transaction may be flagged for checking.

It can be an error or a real rare event. It should not be deleted automatically. Answer 5 explains this task.

### Evolution and trend analysis {#evolution-and-trend-analysis}

This studies change over time. Examples include seasonal sales, a rising demand pattern, or a change in customer activity.

Sequence analysis also considers the order of events, such as one purchase following another. Order matters, unlike a basic unordered basket.

### Summary table {#summary-table}

| Task | Main question |
| --- | --- |
| Description | What is this group like |
| Association | What occurs together |
| Classification | Which known class fits |
| Numeric prediction | What number is likely |
| Clustering | Which cases form groups |
| Outlier analysis | Which cases are unusual |
| Evolution analysis | How does the pattern change |

### Choosing a task {#choosing-a-task}

If a teacher wants an average profile, use description. For pass or fail, use classification. For predicted marks, use numeric prediction. For groups without labels, use clustering.

One project can use several tasks, but their goals and checks should remain clear.

**For 10 to 15 marks:** Define functionality, explain each task with its own example, give the comparison table, and show how task choice depends on the question.

## Answer 3 Classification of mining systems and major issues {#answer-3-classification-of-mining-systems-and-major-issues}

**Study first:** Major issues appear in 4 papers. Ways to classify systems appear in 2 papers.

**Question:** Classify data mining systems and explain major issues.

### Meaning {#meaning-2}

Classifying mining systems means grouping the systems by their features. It is different from a classifier assigning labels to data records.

A system can belong to several groups at once. For example, it can mine transaction data using association rules for retail use.

### Ways to group systems {#ways-to-group-systems}

| Basis | Example groups |
| --- | --- |
| Data source | Relational, warehouse, transaction, web, spatial |
| Kind of knowledge | Association, classification, clustering, trends |
| Technique used | Statistics, machine learning, database methods |
| Application field | Retail, manufacturing, science, finance |
| Level of user guidance | More interactive or more automatic |

The grouping should help explain what data the system handles and what work it performs.

### Issues in mining methods {#issues-in-mining-methods}

A mining system must find patterns useful for the user's task.

- **Poor data:** missing, wrong, or repeated entries can spoil results.
- **Many fields:** many features can make searching harder.
- **Changing data:** old patterns may not fit new records.
- **Background knowledge:** knowledge of the field guides the search.
- **Large data:** the method must handle growth without too much time or memory.

Results also need suitable checks. A pattern that looks good in one data set may fail elsewhere.

Source: [eStudyHindi: Data mining issues](https://estudyhindi.com/2017/04/24/data-mining-issues-problems-hindi/).

### User interaction {#user-interaction}

Users need to state goals, choose data, and understand results. Query tools and clear charts help them refine the task.

A result may be technically correct but useless for the user's question. Explanations and meaningful output are therefore important.

### Performance {#performance}

Large data needs efficient methods. Too many scans, huge candidate sets, or expensive calculations can make a method slow.

Parallel or distributed work can help, but it also needs suitable design. A system must scale in time and memory as data grows.

### Diverse data {#diverse-data}

Tables, text, images, graphs, and streams have different structures. One distance or model may not fit them all.

Data can also come from several sources with different units, names, and levels of quality. Integration must resolve these differences.

### Quality and responsible use {#quality-and-responsible-use}

Missing values, incorrect labels, and unrepresentative samples can weaken results. Personal or sensitive fields also need suitable handling for the actual use.

These are mining-quality and use issues. Adding more data does not automatically solve them.

### Example {#example}

A retailer joins store and web data. It must match product names, avoid repeated orders, choose useful rules, handle many baskets quickly, and present readable results.

This one example shows method, user, performance, and data-type issues together.

**For 10 to 15 marks:** Give the system-grouping table, explain the four major issue groups, add quality points, and work through the retailer example.

## Answer 4 Types of data used for mining {#answer-4-types-of-data-used-for-mining}

**Study next:** Directly asked in December 2025 Q1b.

**Question:** Explain relational, warehouse, transaction, and advanced data types.

### Relational data {#relational-data}

A relational database stores data in tables. Rows are records and columns are fields. Tables can be related through keys.

For example, a Student table has roll, name, and course. A Marks table links roll numbers to subjects and marks.

Mining can use selected tables or a suitable joined view. Joining must not accidentally repeat one example many times.

### Data warehouse {#data-warehouse}

A warehouse brings together data for analysis. It commonly keeps history and consistent definitions from several sources.

For example, a company combines store sales for many years. Analysts compare products, places, and time periods.

A warehouse is a data setting, not itself an algorithm. Mining methods use its prepared data.

### Transaction data {#transaction-data}

A transaction database keeps events such as shopping bills. Each transaction can contain a set of items.

```text
T1: {Bread, Milk}
T2: {Milk, Tea}
T3: {Bread, Milk, Tea}
```

Association mining looks for frequent sets and rules. In the usual Boolean basket setting, an item is present or absent. Buying two units does not count as two separate baskets.

Quantities and spending can be studied by other forms of mining, but their counting rules must be stated.

### Other important data {#other-important-data}

| Data type | Example | Special feature |
| --- | --- | --- |
| Time series | Daily sales | Time order matters |
| Sequence | Order of website actions | Event order matters |
| Spatial | Map locations | Distance and location relations |
| Text | Reports and reviews | Words and context |
| Multimedia | Images, sound, video | Many structured measurements |
| Graph | Linked web pages | Nodes and links |
| Stream | Continuous sensor readings | New values keep arriving |

### Structured and less structured data {#structured-and-less-structured-data}

A table has a clear fixed structure. Text and images may not fit directly into the same kind of row-column features.

They often need feature extraction or another suitable representation before a selected mining method can use them.

### Why data type matters {#why-data-type-matters}

The method must respect the data. Shuffling a time series can destroy useful time information. Treating category codes as ordinary numeric distances can create a false meaning.

Missing values, units, and repeated records need checking for every type. Richer data also creates extra storage and computation needs.

### Example choice {#example-choice}

Use baskets for co-purchases, a time series for sales trends, a graph for link patterns, and labelled records for classification.

**For 10 to 15 marks:** Explain the three main database types fully, give examples, compare advanced types, and show why the structure changes the mining method.

## Answer 5 Outlier analysis {#answer-5-outlier-analysis}

**Study first:** Outlier analysis is named in 4 papers.

**Question:** Explain outlier analysis with examples, methods, and uses.

### Meaning {#meaning-3}

An outlier is a case that differs strongly from the usual pattern under the chosen method. Outlier analysis finds and studies such cases.

An unusual value is not always wrong. It may be a typing error, a rare valid event, or a useful sign of change.

**Noise** is unwanted error or random disturbance. A real outlier can be important signal rather than noise.

### Simple example {#simple-example}

Values are 10, 11, 12, 13, and 100. Most are near 12. The value 100 is far away.

The median is 12. Its absolute differences are 2, 1, 0, 1, and 88. The last case is clearly much farther from the centre in this small example.

This suggests a case for inspection. It does not prove that 100 is impossible.

### Methods {#methods}

**Statistical methods** compare a value with an assumed distribution or a robust summary. A box-plot rule may flag values beyond chosen interquartile limits.

**Distance methods** look for points far from other points. The distance must fit the feature types and scales.

**Density methods** look for points in a much sparser area than nearby groups. A point can be unusual locally even if it is not far from the whole data set's average.

**Model-based methods** use reconstruction or prediction errors. A large error may suggest an unusual case, but the model itself can also be weak.

### Types of outliers {#types-of-outliers}

A global outlier is unusual compared with the whole data. A contextual outlier is unusual only under a condition, such as time or location.

A collective outlier is an unusual group of events. Its individual events may not look strange separately.

For example, a large purchase may be normal for one customer type but unusual for another. Context should guide the check.

### Working steps {#working-steps}

Define normal behaviour and the relevant features. Prepare and scale data if needed. Choose a method and threshold. Rank or flag cases. Inspect them with domain knowledge. Record the final decision.

### Uses and limits {#uses-and-limits}

Uses include equipment monitoring, unusual activity checks, data-quality review, and finding rare scientific events.

A low threshold may raise many false alarms. A high threshold may miss useful rare events. High-dimensional distances and changing behaviour can make the problem harder.

Do not delete every flagged case automatically. First decide whether it is an error or a real event worth keeping.

**For 10 to 15 marks:** Define outlier and noise, show the numeric example, explain method groups and outlier types, and give the workflow, uses, and limits.
