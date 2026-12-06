---
title: "Unit 3 Data Preparation and Description"
sidebar_label: "Unit 3: Data Preparation and Description"
---

Good mining starts with suitable data. This unit explains cleaning, combining, changing, and reducing data. It also explains how to state a mining task and describe groups.

## Answer 1 Data cleaning and missing values {#answer-1-data-cleaning-and-missing-values}

**Study first:** Cleaning appears in all 6 papers.

**Question:** Define data cleaning. Explain cleaning activities and ways to fill missing values.

### Meaning {#meaning}

**Data cleaning** handles problems in collected data: missing values, typing errors, repeated rows, or codes used in different ways.

Marks above the allowed maximum need checking. A missing mark needs a clear rule; it should not silently become zero.

**Noise** means unwanted error or variation. An unusual value is not always noise. Check it before removing it.

Source: [eStudyHindi: Data preprocessing](https://estudyhindi.com/2019/07/30/data-preprocessing-in-hindi/).

### Main activities {#main-activities}

1. Find missing or incomplete fields.
2. Check valid ranges and types.
3. Match inconsistent names and units.
4. Detect accidental duplicate records.
5. Study noise and unusual values.
6. Correct, flag, or remove records using stated rules.
7. Check the result and keep a record of changes.

For example, age -5 is an invalid entry under an ordinary age rule. An age of 100 may be rare but valid. These cases should not be treated identically.

### Missing values {#missing-values}

| Method | Easy meaning | Main limit |
| --- | --- | --- |
| Ignore the record | Remove a case that cannot be used | Can lose useful data or distort the sample |
| Manual filling | Ask a person to supply the value | Slow for large data |
| Global constant | Use a label such as Unknown | Can create an artificial group |
| Mean or median | Use a central numeric value | Can reduce variation |
| Class-based value | Use a group-specific summary when valid | Needs suitable known groups |
| Predictive filling | Estimate from other fields | Can be wrong and needs checking |

For ages 20, 22, missing, and 24, the observed mean is 22. Filling with 22 is one possible rule. It is not proof that the missing person's real age is 22.

A median can be less affected by extreme values than a mean. The most common value can fill a categorical field in some settings.

### Noise smoothing {#noise-smoothing}

Binning sorts values and groups nearby ones. It may replace them with a bin mean or boundary. For a bin 4, 8, 9, the mean is seven.

Regression can estimate a trend. Clustering can help identify distant cases. These are possible tools, not automatic reasons to overwrite a real measurement.

### Inconsistency and duplicates {#inconsistency-and-duplicates}

Convert equivalent units correctly. Map codes such as M and Male to a shared definition when appropriate. Use reliable keys to find repeats.

Two people with the same name are not automatically duplicates. Keep enough identifying fields for the actual task.

### Correct workflow {#correct-workflow}

Profile the data, choose rules, apply them, check results, and record changes. In a predictive task, learn filling rules from training data rather than the final test data.

### Benefits and limits {#benefits-and-limits}

Cleaning can improve reliability and reduce misleading patterns. But a cleaning rule can also add error. Missingness itself may carry information, and some problems cannot be repaired from the available records.

**For 10 to 15 marks:** Define cleaning, explain activities, compare missing-value methods, show an example, discuss smoothing and duplicates, and give the workflow and limits.

## Answer 2 Integration transformation and normalization {#answer-2-integration-transformation-and-normalization}

**Study next:** Integration appears in 2 papers. Transformation or scaling appears in 2 papers. The exact age problem is from June 2025.

**Question:** Compare cleaning and transformation. Explain integration and solve min-max normalization.

### Integration {#integration}

Integration combines data from several sources into a consistent view.

First match schemas, which means deciding which fields have the same meaning. Then match entities, which means deciding which records refer to the same real object.

For example, StudentID in one system may match RollNo in another. But a shared name alone may not be enough to match people.

Resolve units, time formats, codes, and repeated facts. Check whether joining tables multiplies rows unexpectedly.

### Transformation {#transformation}

**Transformation** changes data into a form a mining method can use.

Examples include scaling numbers, adding daily sales into monthly totals, and creating age bands.

Cleaning fixes quality problems. Transformation changes how data is represented. **Normalization** is one transformation that puts numbers on a suitable scale.

Source: [eStudyHindi: Data preprocessing](https://estudyhindi.com/2019/07/30/data-preprocessing-in-hindi/).

### Min max formula {#min-max-formula}

To map x from old bounds min and max to new bounds a and b:

```text
new x = a + ((x-min)/(max-min))*(b-a)
```

For the range zero to one, this becomes `(x-min)/(max-min)`.

### Exact June 2025 problem {#exact-june-2025-problem}

The ages are:

```text
13, 15, 16, 16, 19, 20, 23, 29, 35, 41, 44, 53, 62, 69, 72
```

Transform age 45 to the range [0,1]. Minimum is 13 and maximum is 72.

```text
new age = (45-13)/(72-13)
        = 32/59
        = 0.54237288...
        ≈ 0.5424
```

The new value shows the position of 45 within the old range. It is not a probability that someone is 45.

### Other scaling forms {#other-scaling-forms}

Z-score standardisation uses `(x-mean)/standard deviation`. Decimal scaling divides by a suitable power of ten.

Min-max scaling is sensitive to extreme bounds. Z-scores are not restricted to zero to one. If the old values are all equal, min-max's denominator is zero and a handling rule is needed.

### Training and new data {#training-and-new-data}

Fit scaling parameters on training data when making a predictive model. Reuse the saved parameters for validation and testing.

A future value outside the old min-max range may scale outside [0,1]. Do not claim that every future value must remain inside unless clipping is part of the stated rule.

**For 10 to 15 marks:** Explain integration and transformation, compare with cleaning, state the formula, solve the exact age example, and discuss other forms and special cases.

## Answer 3 Reduction discretization and concept hierarchies {#answer-3-reduction-discretization-and-concept-hierarchies}

**Study next:** Directly asked in December 2025. General preprocessing is also asked in December 2024.

**Question:** Explain data reduction, discretization, and concept hierarchy generation.

### Data reduction {#data-reduction}

Reduction makes a smaller representation that keeps enough useful information for the chosen analysis.

The aim is to save storage and computation. It is not simply deleting records until the file is small.

### Main reduction methods {#main-reduction-methods}

| Method | Meaning | Example |
| --- | --- | --- |
| Aggregation | Combine detail into summaries | Daily sales to monthly sales |
| Feature selection | Keep useful original fields | Drop a repeated measurement |
| Dimension reduction | Make fewer derived features | PCA components |
| Sampling | Use a suitable subset of cases | A representative sample |
| Numerosity reduction | Replace many records with a model or summary | A histogram or cluster summary |
| Compression | Store using a smaller code | Lossless or task-appropriate lossy coding |

PCA is a linear method that finds directions of large variation. High variation is not always the same as high prediction usefulness.

Sampling must fit the task. A tiny sample may miss rare but important events.

### Discretization {#discretization}

Discretization changes numeric values into intervals or categories.

For values from 10 to 40, two equal-width intervals have width 15. We can define `[10,25)` and `[25,40]`. The closing rules matter so a boundary value is not counted twice.

Equal-frequency binning tries to put similar numbers of cases in bins. Equal-width binning uses equal numeric widths. Ties can make perfectly equal bin counts difficult.

Some methods use class labels to choose useful cuts. If labels are used, fit those choices on training data.

### Concept hierarchy {#concept-hierarchy}

A concept hierarchy gives levels from detail to general ideas.

```text
City → State → Country
Item → Category → Department
Age value → Age band → All ages
```

Hierarchy generation may use schema links, expert knowledge, or suitable numeric intervals. A higher level describes more cases with less detail.

### Example {#example}

Exact ages 19, 22, and 24 may map to one stated age band. Several city names may map to their state. A summary can then compare age bands or states rather than every exact value.

The labels and boundaries must be defined. “Young” does not have one fixed numeric meaning in every task.

### Benefits and limits {#benefits-and-limits-1}

These methods can make patterns easier to see and reduce search cost. They also lose detail in many forms.

A broad interval can hide a useful boundary. A hierarchy can hide differences between cities. Choose the level using the analysis goal and check what information is lost.

### Link to preprocessing {#link-to-preprocessing}

Cleaning improves quality, integration combines sources, transformation changes form, and reduction reduces size. A real preparation process can use all four.

**For 10 to 15 marks:** Define all three main topics, compare methods, work the bin example, draw hierarchies, and explain benefits and information loss.

## Answer 4 Mining primitives languages and system architecture {#answer-4-mining-primitives-languages-and-system-architecture}

**Study first:** Primitives appear in 3 papers. Languages and architecture each appear in 2 papers.

**Question:** Explain mining primitives and languages. Draw a typical mining system.

### Meaning {#meaning-1}

A mining task needs a clear specification. A **primitive** is one basic part used to state that task.

We must tell the system what data to use, what knowledge to find, and how to judge and show the result.

### Five main primitives {#five-main-primitives}

1. **Task-relevant data:** database, tables, fields, records, and conditions.
2. **Kind of knowledge:** association, classification, clustering, or description.
3. **Background knowledge:** hierarchies and domain facts.
4. **Interestingness measures:** thresholds such as support and confidence.
5. **Presentation:** rules, tables, charts, or another result form.

For a basket task, choose valid shop bills, request association rules, give product categories, set thresholds, and ask for a readable rule table.

### Mining language {#mining-language}

A data-mining query language lets a user express these choices. DMQL is a common textbook name for this idea.

A teaching specification may look like this:

```text
DATA: valid retail baskets
TASK: find association rules
BACKGROUND: product category hierarchy
MINIMUM SUPPORT: 60 percent
MINIMUM CONFIDENCE: 80 percent
OUTPUT: rules with counts and measures
```

This is an illustrative specification, not a command guaranteed to run in one software package. Actual query syntax depends on the tool.

Ordinary SQL can select, join, and summarise data. A mining system may add model or pattern operations around those queries.

### Typical architecture {#typical-architecture}

```text
Data sources → preparation → database or warehouse server
                                      |
                               Mining engine
                                  ↕       ↕
                           Knowledge   Pattern evaluation
                              base          |
                                      User interface
```

The **mining engine** runs methods such as classification, clustering, and association analysis.

**Pattern evaluation** checks which results are useful. The **knowledge base** holds field knowledge to guide searching and checking.

The **user interface** lets people state tasks and inspect results. Data sources and the database or warehouse server supply records.

For common item pairs, the engine finds candidates. Evaluation checks them against chosen rules. The interface shows the results.

Source: [eStudyHindi: Data mining architecture](https://estudyhindi.com/2019/02/19/data-mining-architecture-hindi/).

### Working example {#working-example}

The user requests frequent purchase rules. The server selects the basket data. The engine runs Apriori. Evaluation applies support and confidence thresholds. The interface shows valid rules and lets the user refine the task.

### Integration levels {#integration-levels}

A mining tool may work mostly outside a database, use it mainly to retrieve data, or cooperate closely with database functions. Textbooks call these no coupling, loose coupling, semi-tight coupling, and tight coupling.

Closer cooperation can reuse indexing and query work. But it also needs a suitable system design.

### Important difference {#important-difference}

A warehouse architecture explains loading, storage, and analysis tiers. A mining-system architecture explains how the mining engine, knowledge, evaluation, and user interaction fit together. The diagrams are related but answer different questions.

**For 10 to 15 marks:** Explain all five primitives, give a task specification, draw and explain the architecture, trace one request, and mention database integration levels.

## Answer 5 Concept description characterization and comparison {#answer-5-concept-description-characterization-and-comparison}

**Study next:** Concept or class description is named in May 2024 and December 2025.

**Question:** Explain concept description, characterization, comparison, and analytical characterization.

### Meaning {#meaning-2}

A concept or class description summarises the important features of a chosen group. It helps answer “What is this group like?”

It is different from training a classifier to predict the class of a new record. Description explains known groups; classification learns a prediction rule.

### Characterization {#characterization}

Characterization describes one target class. For example, describe high-scoring students using course, attendance, and study level summaries.

The output may be a table, chart, or general rule with counts. It should avoid unnecessary identifiers such as every student's name.

### Comparison {#comparison}

Comparison studies how the target class differs from one or more contrasting classes.

For example, compare high-scoring students with other students. Use the same definitions and meaningful summary measures for both groups.

### Steps {#steps}

1. Choose target and comparison groups if needed.
2. Select relevant fields.
3. Remove identifiers that do not help describe the group.
4. Generalise detailed values using suitable hierarchies.
5. Aggregate counts or numeric summaries.
6. Compare rates and patterns.
7. Present clear results with the group definitions.

Generalisation can change cities to states or exact ages to age bands. It reduces detail, so choose levels carefully.

### Worked comparison {#worked-comparison}

Suppose 20 of 100 target students take an optional course. In a comparison class, 40 of 400 take it.

The counts are 20 and 40, but the rates are 20 percent and 10 percent. The target group has the higher rate despite the smaller raw count.

This shows why class size matters. A comparison using only the counts would be misleading.

### Attribute oriented induction {#attribute-oriented-induction}

A textbook method called attribute-oriented induction generalises selected attributes using concept hierarchies, removes unsuitable detail, and combines matching generalised rows.

For example, several cities may become one state value. Identical state-course rows can then be combined with counts.

### Analytical characterization {#analytical-characterization}

Analytical characterization also studies which attributes are relevant for describing the class. A field that is nearly identical in every class may give little useful distinction.

Relevance measures can help choose fields, but they must fit the data and task. A statistical relation does not by itself prove a cause.

### Output and limits {#output-and-limits}

Show group definitions, counts, proportions, and the generalisation levels used. Very broad summaries can hide important differences. Small groups can give unstable percentages.

Do not turn an observed group tendency into a statement that every member has the same property.

**For 10 to 15 marks:** Define description, compare characterization and discrimination, explain steps, solve the rate example, and discuss generalisation and analytical relevance.
