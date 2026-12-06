---
title: "Unit 2 Warehouses and OLAP"
sidebar_label: "Unit 2: Warehouses and OLAP"
---

This unit explains how data is kept for analysis. Learn the warehouse diagram, database comparison, cube operations, and schemas first.

## Answer 1 Data warehouse operational databases and data marts {#answer-1-data-warehouse-operational-databases-and-data-marts}

**Study first:** Warehouse comparisons or benefits appear in 5 papers. Data marts are directly asked in November 2022.

**Question:** What is a warehouse? Compare it with an operational database and explain its benefits.

### Meaning {#meaning}

A **data warehouse** brings together data from different sources for analysis. It keeps useful history so people can compare periods and make decisions.

A college may combine admission, fee, and exam data to study yearly results.

An **operational database** supports daily work, such as adding a payment. A warehouse supports wider questions, such as how collections changed over several years.

Source: [eStudyHindi: Data warehousing](https://estudyhindi.com/2015/10/04/data-warehousing-in-hindi/).

### Four common features {#four-common-features}

1. **Subject oriented:** organised around a topic, such as sales or students.
2. **Integrated:** source codes, names, and units are put into a common form.
3. **Time variant:** records include time so periods can be compared.
4. **Nonvolatile:** normal use mainly reads loaded data for analysis, rather than making frequent small transaction changes.

Nonvolatile does not mean data can never be refreshed or corrected. It describes the usual use.

Source: [eStudyHindi: Data warehousing](https://estudyhindi.com/2015/10/04/data-warehousing-in-hindi/).

### OLTP and OLAP {#oltp-and-olap}

**OLTP** means Online Transaction Processing. It handles daily operations. **OLAP** means Online Analytical Processing. It helps study data and summaries.

| Point | OLTP | OLAP |
| --- | --- | --- |
| Work | Daily transactions | Analyse patterns and history |
| Example | Save one ticket booking | Compare yearly bookings by route |
| Queries | Short reads and updates | Larger scans and summaries |
| Data focus | Detailed working records | Historical and grouped views |
| Common design | Normalised tables | Models suited to analysis |

These are common choices, not fixed rules. Operational databases may keep history too.

Source: [eStudyHindi: OLTP and OLAP](https://estudyhindi.com/2016/01/27/oltp-olap-in-hindi/).

### Benefits {#benefits}

A warehouse gives a shared view of data, consistent definitions, historical comparison, and a base for reports and mining.

It can reduce the load of large analysis queries on operational systems. It also lets analysts use prepared data rather than repeatedly joining and cleaning raw sources.

### Data mart {#data-mart}

A data mart serves a smaller subject area or department. A sales mart may focus on products, customers, and sales measures.

A dependent mart gets data from an enterprise warehouse. An independent mart gets data directly from sources. A hybrid approach can use both.

A mart is not automatically a separate physical computer. Its defining idea is its focused scope.

### Limits {#limits}

Building a warehouse needs time, storage, clear data rules, and maintenance. Source changes can break loading rules. Data may be delayed, depending on the refresh plan.

Good storage alone does not guarantee correct decisions. Users must understand definitions and data quality.

**For 10 to 15 marks:** Define a warehouse, explain its four features, give the comparison table, explain benefits and marts, and mention limits.

## Answer 2 Three tier warehouse architecture and implementation {#answer-2-three-tier-warehouse-architecture-and-implementation}

**Study first:** Architecture appears in 4 papers. Implementation appears in 2 papers.

**Question:** Draw and explain warehouse architecture. Give implementation steps.

### Meaning {#meaning-1}

Architecture means the main parts and how they connect. A common exam answer uses three tiers, or levels.

```text
Operational databases / files / other sources
                    |
          Extract, clean, transform, load
                    |
        Bottom tier: warehouse database
         + metadata + optional data marts
                    |
       Middle tier: OLAP or analysis server
                    |
 Top tier: reports, dashboards, queries, mining
```

A staging area may hold data during preparation before it enters the warehouse.

### Bottom tier {#bottom-tier}

This tier stores warehouse data. Loading tools collect source data and prepare it.

**ETL** means Extract, Transform, Load. Extraction gets data from sources. Transformation cleans and converts it. Loading puts it into the target.

Some systems use ELT, loading before some transformations. For the standard diagram, explain ETL clearly.

### Middle tier {#middle-tier}

The OLAP server supports multidimensional analysis and summaries. It may use relational tables, cube storage, or a combination.

It helps users ask for sales by product, region, and time without thinking only about raw table rows.

### Top tier {#top-tier}

Users work with reports, charts, ad hoc queries, and mining tools. Ad hoc means a query made for a particular current question.

This tier should show definitions and suitable access so results are understandable.

### Metadata {#metadata}

Metadata is information about the data. It records field meanings, source mappings, units, keys, loading rules, and refresh times.

For example, it should make clear whether sales means gross sales or sales after returns. Without this, two reports may seem to disagree.

### Implementation steps {#implementation-steps}

1. Gather user questions and required measures.
2. Identify sources and quality problems.
3. Choose the grain of each fact table.
4. Design facts, dimensions, and keys.
5. Build and test loading rules.
6. Load history and check totals against sources.
7. Build useful summaries, indexes, and reports.
8. Set refresh, access, backup, and maintenance plans.

**Grain** means what one fact row represents. It might be one bill line or one product-store-day summary. Mixing grains can cause incorrect totals.

### Example {#example}

A retail warehouse combines store bills. One fact row represents one bill line. Product, store, and date dimensions describe it. ETL matches source product codes to common keys. Reports then compare sales over time.

### Challenges {#challenges}

Different source units, missing keys, late records, and changing dimension values need clear rules. Test both the loaded rows and the final report totals. Performance tuning must preserve correct answers.

**For 10 to 15 marks:** Draw the diagram, explain all tiers, ETL and metadata, give implementation steps, and work through a retail example.

## Answer 3 Multidimensional models data cubes and OLAP operations {#answer-3-multidimensional-models-data-cubes-and-olap-operations}

**Study first:** Models or cubes appear in 5 papers. OLAP idea, operations, or role also appears in 5 papers.

**Question:** Explain a data cube and OLAP operations with examples.

### Meaning {#meaning-2}

A multidimensional model views measurements through several descriptive directions called **dimensions**.

A **measure** is a value to analyse, such as sales amount. Dimensions might be product, store, and month.

A cube organises these measures by combinations of dimension values. It can have more than three dimensions despite the word cube.

### Example base data {#example-base-data}

| Product | Store | Month | Sales |
| --- | --- | --- | --- |
| P1 | S1 | Jan | 10 |
| P1 | S1 | Feb | 20 |
| P2 | S1 | Jan | 5 |
| P1 | S2 | Jan | 7 |

The total is 42. January has 22 and February has 20.

A cube view can show product by store for a chosen month. Another can show monthly totals across all stores.

### Roll up {#roll-up}

Roll up moves to a higher summary level. Months can roll up to a quarter. Store values can roll up to a region.

For this example, Jan and Feb in the first quarter contribute a total of 42 across the shown records.

### Drill down {#drill-down}

Drill down moves to more detail. From a quarterly total, view individual months. From a region total, view stores.

This requires suitable stored detail or access to the lower-level data. A summary alone cannot recover every original row.

### Slice {#slice}

Slice fixes one dimension value. Fix Month=Jan and study the remaining product-store view. The shown January slice totals 22.

### Dice {#dice}

Dice chooses a subcube using values or ranges across dimensions. Select Product=P1 and Store=S1 across the shown months. The result totals 30.

### Pivot {#pivot}

Pivot changes the display orientation. Swap product rows and store columns, for example. It changes the view, not the underlying sales values.

### Dimension hierarchies {#dimension-hierarchies}

A hierarchy gives levels such as day, month, quarter, and year. A product hierarchy can be item, category, and department.

The rules must be clear. A wrong hierarchy or many-to-many join can double-count facts.

### Measures and summaries {#measures-and-summaries}

Sales amount may be summed across suitable dimensions. An average needs a sum and count for correct merging. Do not average two group averages blindly when their group sizes differ.

Some measures, such as account balances, cannot be added across time in the same way as sales amounts.

### Role in mining {#role-in-mining}

OLAP helps explore data and choose useful views. Mining can then find patterns or build models. Viewing a cube is not automatically the same as discovering a predictive pattern.

**For 10 to 15 marks:** Define dimensions and measures, show the table or cube diagram, explain all five operations on the same data, and discuss hierarchies and correct aggregation.

## Answer 4 Star snowflake and fact constellation schemas {#answer-4-star-snowflake-and-fact-constellation-schemas}

**Study first:** Schema questions appear in 3 papers.

**Question:** Draw a snowflake schema and compare warehouse schema types.

### Meaning {#meaning-3}

A schema describes data tables and their links. In a dimensional warehouse, a fact table stores measurements and dimension keys.

Dimension tables describe the facts. They may hold product, store, customer, or time details.

### Star schema {#star-schema}

A star has a central fact table linked directly to dimension tables.

```text
                 Date
                  |
Product ─── SalesFact ─── Store
                  |
               Customer
```

SalesFact might contain DateKey, ProductKey, StoreKey, CustomerKey, Quantity, and SalesAmount.

Each key links to the matching descriptive record. A primary key identifies one dimension row. A foreign key in the fact table points to it.

### Snowflake schema {#snowflake-schema}

A snowflake splits some dimension information into related tables.

```text
Category ── Product ── SalesFact ── Store ── City ── State
                          |
                         Date
```

Product links to Category. Store links to City, and City links to State. This reduces repeated descriptive values in some designs.

The split is called normalisation of database tables. It is different from scaling numeric values to zero to one.

### Fact constellation {#fact-constellation}

A fact constellation has several fact tables sharing dimensions. SalesFact and ShipmentFact might share Product and Date.

Each fact table must have its own clear grain. A shipment row and a bill line need not mean the same event.

### Comparison {#comparison}

| Point | Star | Snowflake |
| --- | --- | --- |
| Dimension layout | Usually wider direct tables | Some dimensions split into linked tables |
| Query joins | Often fewer | Often more |
| Repeated descriptions | Can be higher | Can be lower |
| Ease for users | Often simple | Can need more navigation |

These are common trade-offs, not a guarantee of speed on every database. Storage engine, indexes, data size, and query design matter too.

### Worked use {#worked-use}

To find sales by state in the snowflake, join SalesFact to Store, then City, then State, and sum SalesAmount under the right keys.

If a join matches several unexpected dimension rows, totals can be repeated. Correct keys and grain prevent this mistake.

### Design steps {#design-steps}

Choose the business event, set the row grain, identify measures, choose dimensions, define keys and hierarchies, then test joins and totals.

A schema should support the actual questions. Do not choose extra splitting only because a more complicated diagram looks better.

**For 10 to 15 marks:** Define facts and dimensions, draw star and snowflake, explain keys and grain, compare them, and describe fact constellation with an example.

Reference for schema definitions: [Oracle warehouse logical design guide](https://docs.oracle.com/en/database/oracle/oracle-database/26/dwhsg/data-warehouse-logical-design.html).

## Answer 5 Cube computation and OLAP server types {#answer-5-cube-computation-and-olap-server-types}

**Study next:** Cube computation is directly asked in 2 papers. Server types appear in December 2024.

**Question:** Explain efficient cube computation and compare ROLAP, MOLAP, and HOLAP.

### Cube computation {#cube-computation}

A data cube may contain summaries for many combinations of dimensions. A summary at one chosen combination is often called a **cuboid**.

For Product, Store, and Month, with each dimension either present or replaced by ALL, there are eight possible cuboids:

```text
(Product,Store,Month)
(Product,Store), (Product,Month), (Store,Month)
(Product), (Store), (Month)
() meaning the grand total
```

This gives `2^3=8`. With D dimensions and that same one-level-plus-ALL assumption, there are `2^D` cuboids. Extra hierarchy levels change the counting problem.

### Materialisation {#materialisation}

Materialisation means storing a computed summary for later use.

| Choice | Meaning | Trade-off |
| --- | --- | --- |
| None | Compute summaries when asked | Less saved summary space, more query work |
| Full | Store every chosen cuboid | Fast access to stored summaries, more space and refresh work |
| Partial | Store selected summaries | Balance common query speed with storage |

### Ways to save work {#ways-to-save-work}

Use a detailed or already computed cuboid to derive higher summaries. Share scans among related grouping tasks. Store often-used totals. Use suitable indexes and partitions. Refresh only changed contributions when the measures and update rules allow it.

For count-based iceberg cubes, keep only cells meeting a threshold. Count's pruning properties can avoid work on groups that cannot reach the threshold. Do not assume every arbitrary measure has the same pruning rule.

### Correct aggregate handling {#correct-aggregate-handling}

SUM, COUNT, MIN, and MAX can be combined from suitable group summaries. AVG needs both sum and count. Exact median does not generally have the same simple fixed-size merge summary.

For groups of size one and nine, giving both group averages equal weight gives a wrong overall average unless their sizes happen to fit.

### OLAP servers {#olap-servers}

**ROLAP**, Relational OLAP, uses relational storage and queries for multidimensional analysis. It can use SQL groupings and summary tables.

**MOLAP**, Multidimensional OLAP, uses multidimensional structures and often precomputed summaries. Suitable cube access can be fast, but storage and refresh costs matter.

**HOLAP**, Hybrid OLAP, combines relational detail with multidimensional summary handling in a suitable design.

### Comparison {#comparison-1}

| Point | ROLAP | MOLAP | HOLAP |
| --- | --- | --- | --- |
| Main idea | Relational representation | Multidimensional representation | Combination |
| Typical focus | Large detailed tables | Direct cube analysis | Detail plus fast summaries |
| Main trade-off | Query computation | Cube size and maintenance | Added design complexity |

These are standard teaching categories. Real products may combine ideas rather than fit one simple box.

**For 10 to 15 marks:** Explain cuboids and the eight-count example, compare storage choices, give efficiency methods, and explain the three server types.
