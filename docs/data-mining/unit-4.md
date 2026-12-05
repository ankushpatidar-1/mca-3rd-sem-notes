---
title: "Unit 4 Association Rules and Apriori"
sidebar_label: "Unit 4: Association Rules and Apriori"
---

Apriori appears in every supplied paper. Study its idea, the difference between support and confidence, and the worked tables. Count an item once per transaction in these Boolean basket problems.

## Answer 1 Association rules market baskets support and confidence {#answer-1-association-rules-market-baskets-support-and-confidence}

**Study first:** Association and market-basket questions appear in 3 papers. Related Apriori questions appear in all 6.

**Question:** Explain market basket analysis and association rules. Define support and confidence.

### Meaning {#meaning}

Market basket analysis studies items bought together. A transaction is one basket or bill. An itemset is a set of items.

An association rule has the form `X → Y`, where X and Y do not share items. It says baskets containing X often also contain Y.

X is the left side or antecedent. Y is the right side or consequent.

### Support count and support {#support-count-and-support}

Support count is the number of transactions containing an itemset. Support is that count divided by the total number of transactions.

```text
support(X→Y) = count(X union Y) / total transactions
```

The rule's support uses the union of both sides. It does not use only the left side.

### Confidence {#confidence}

```text
confidence(X→Y) = count(X union Y) / count(X)
```

Confidence is the fraction of X baskets that also contain Y. The denominator is the left-side count. So changing rule direction can change confidence.

### Worked example {#worked-example}

There are five baskets. Three have bread and milk. One has only milk. One has tea.

```text
count(Bread)=3
count(Milk)=4
count(Bread,Milk)=3
```

Support of Bread→Milk is `3/5=60 percent`. Confidence is `3/3=100 percent`.

For Milk→Bread, support stays 60 percent, but confidence is `3/4=75 percent`.

With minimum support 60 percent and minimum confidence 80 percent, only the first direction meets both thresholds.

### Frequent sets and strong rules {#frequent-sets-and-strong-rules}

A frequent itemset meets the support threshold. A strong rule meets the stated support and confidence thresholds.

A frequent set does not automatically make every rule direction strong. The left-side denominator still matters.

If confidence is not given, do not invent a threshold and claim a complete strong-rule answer.

### Lift {#lift}

Lift compares confidence with how common Y already is:

```text
lift(X→Y) = confidence(X→Y) / support(Y)
```

In the bread example, lift is `1/0.8=1.25`. A value above one suggests positive association under this measure. It is not proof of cause and effect.

### Uses and limits {#uses-and-limits}

Rules can support shelf studies, related-item suggestions, and purchase analysis. But very common items can create high confidence without much surprise. Rare patterns may need careful checking.

A rule from one shop or season may not hold elsewhere. Check enough data and use practical meaning, not only one high score.

**For 10 to 15 marks:** Define basket, itemset, and rule, give formulas, solve both directions of the example, separate frequent sets from strong rules, and discuss uses and limits.

## Answer 2 Apriori algorithm and rule generation {#answer-2-apriori-algorithm-and-rule-generation}

**Study first:** Apriori appears in all 6 papers. Rule generation is directly named in 2 papers.

**Question:** Explain Apriori and generating association rules from frequent itemsets.

### Main idea {#main-idea}

Apriori finds frequent itemsets level by level. First it finds frequent one-item sets. Then it forms pairs, triples, and larger sets.

It uses this property: every subset of a frequent itemset must also be frequent.

If an itemset is infrequent, no larger set containing it can be frequent under the same ordinary support threshold. Adding items cannot increase the number of matching baskets.

### Important names {#important-names}

`Ck` is the set of candidate k-itemsets to count. `Lk` is the set of k-itemsets that pass minimum support.

A candidate is a possible answer that still needs checking.

### Steps {#steps}

1. Read minimum support and convert it to a required count.
2. Scan the transactions and count each item.
3. Keep frequent one-itemsets as L1.
4. Join suitable frequent sets to propose larger candidates.
5. Prune a candidate if any required smaller subset is infrequent.
6. Scan and count the remaining candidates.
7. Keep those meeting support as the next L level.
8. Repeat until no more frequent sets can be made.

### Count threshold {#count-threshold}

For N transactions and support fraction s:

```text
minimum count = ceiling(N*s)
```

Ceiling means round up to a whole number. For nine transactions at 20 percent, the count is two. For four at 60 percent, it is three.

### Small pruning example {#small-pruning-example}

Suppose `{A,B}` and `{A,C}` are frequent but `{B,C}` is not. The triple `{A,B,C}` must be rejected before counting because one of its pairs is infrequent.

The opposite is not guaranteed: all frequent pairs do not prove the triple is frequent. We still count the triple.

### Rule generation {#rule-generation}

For each frequent set F with at least two items:

1. Choose a nonempty proper subset A.
2. Let the right side be `F minus A`.
3. Compute `count(F)/count(A)`.
4. Keep the rule if confidence meets the threshold.

For a triple ABC, possible left sides are A, B, C, AB, AC, and BC. This creates six possible rules before confidence filtering.

Every such rule has the support of ABC. Its confidence depends on the chosen left side.

### Benefits and limits {#benefits-and-limits}

Apriori is clear and prunes many impossible candidates. It gives an exact result under the stated basket and threshold rules.

But many frequent items can create huge candidate lists. Repeated full scans can be slow. Long frequent patterns are especially expensive.

**For 10 to 15 marks:** State the property, define Ck and Lk, give all steps, explain ceiling and pruning, describe rule generation, and give benefits and limits.

Reference for the method: [Jian Pei's frequent-pattern mining slides](https://www2.cs.sfu.ca/CourseCentral/741/jpei/slides/Frequent%20pattern%20mining%201.pdf).

## Answer 3 All worked Apriori problems from the papers {#answer-3-all-worked-apriori-problems-from-the-papers}

**Study first:** Numerical Apriori appears in 5 papers. November 2023 and May 2024 share the same table.

**Question:** Find all frequent itemsets. Generate confidence-based rules only when requested or when the confidence threshold is supplied.

### November 2023 and May 2024 {#november-2023-and-may-2024}

Both use these nine transactions:

| TID | Items |
| --- | --- |
| 1 | {a,b,e} |
| 2 | {b,d} |
| 3 | {b,c} |
| 4 | {a,b,d} |
| 5 | {a,c} |
| 6 | {b,c} |
| 7 | {a,c} |
| 8 | {a,b,c,e} |
| 9 | {a,b,c} |

Minimum support is 20 percent. Required count is `ceiling(9*0.2)=2`.

**C1 counts and L1 result**

| Candidate | Count | Frequent |
| --- | --- | --- |
| {a} | 6 | Yes |
| {b} | 7 | Yes |
| {c} | 6 | Yes |
| {d} | 2 | Yes |
| {e} | 2 | Yes |

**C2 counts and L2 result**

| Candidate | Count | Frequent |
| --- | --- | --- |
| {a,b} | 4 | Yes |
| {a,c} | 4 | Yes |
| {a,d} | 1 | No |
| {a,e} | 2 | Yes |
| {b,c} | 4 | Yes |
| {b,d} | 2 | Yes |
| {b,e} | 2 | Yes |
| {c,d} | 0 | No |
| {c,e} | 1 | No |
| {d,e} | 0 | No |

**C3 counts and L3 result**

| Candidate | Count | Frequent |
| --- | --- | --- |
| {a,b,c} | 2 | Yes |
| {a,b,e} | 2 | Yes |

All five single items pass. The frequent pairs are ab, ac, ae, bc, bd, and be. Only abc and abe pass among triples.

The four-item candidate abce is pruned because some of its three-item subsets are not frequent. No larger frequent set can exist.

Final answer: five one-itemsets, six pairs, and two triples, making **13 frequent nonempty itemsets**. No confidence threshold is given, so there is no separate complete strong-rule filter to apply.

### December 2024 {#december-2024}

| TID | Items |
| --- | --- |
| T1 | {K,A,D,B} |
| T2 | {D,A,C,E,B} |
| T3 | {C,A,B,E} |
| T4 | {B,A,D} |

Support is 60 percent and confidence is 80 percent. Required count is `ceiling(4*0.6)=3`.

**C1 counts and L1 result**

| Candidate | Count | Frequent |
| --- | --- | --- |
| {A} | 4 | Yes |
| {B} | 4 | Yes |
| {C} | 2 | No |
| {D} | 3 | Yes |
| {E} | 2 | No |
| {K} | 1 | No |

**C2 counts and L2 result**

| Candidate | Count | Frequent |
| --- | --- | --- |
| {A,B} | 4 | Yes |
| {A,D} | 3 | Yes |
| {B,D} | 3 | Yes |

**C3 counts and L3 result**

| Candidate | Count | Frequent |
| --- | --- | --- |
| {A,B,D} | 3 | Yes |

The frequent sets are A, B, D, AB, AD, BD, and ABD. That is **seven sets**. C and E have only two occurrences, so they fail 60 percent support.

For example, confidence of A→D is `3/4=75 percent`, so it fails 80 percent. D→A has `3/3=100 percent` and passes.

All rules meeting both thresholds are:

| Rule | Support | Confidence |
| --- | --- | --- |
| {A} → {B} | 100% | 100% |
| {B} → {A} | 100% | 100% |
| {D} → {A} | 75% | 100% |
| {D} → {B} | 75% | 100% |
| {D} → {A,B} | 75% | 100% |
| {A,D} → {B} | 75% | 100% |
| {B,D} → {A} | 75% | 100% |

The printed question asks for frequent sets but also gives confidence. The frequent-set list is the main answer. The rule table is the separate confidence calculation.

### June 2025 {#june-2025}

The baskets are letter sets:

| TID | Printed basket | Distinct items used |
| --- | --- | --- |
| T1 | MONKEY | {M,O,N,K,E,Y} |
| T2 | DONKEY | {D,O,N,K,E,Y} |
| T3 | MAKE | {M,A,K,E} |
| T4 | MUCKY | {M,U,C,K,Y} |
| T5 | COOKIE | {C,O,K,I,E} |

COOKIE has O twice in the word, but O is present once in this transaction set.

Support is 60 percent and confidence is 80 percent. Required count is `ceiling(5*0.6)=3`.

**C1 counts and L1 result**

| Candidate | Count | Frequent |
| --- | --- | --- |
| {A} | 1 | No |
| {C} | 2 | No |
| {D} | 1 | No |
| {E} | 4 | Yes |
| {I} | 1 | No |
| {K} | 5 | Yes |
| {M} | 3 | Yes |
| {N} | 2 | No |
| {O} | 3 | Yes |
| {U} | 1 | No |
| {Y} | 3 | Yes |

**C2 counts and L2 result**

| Candidate | Count | Frequent |
| --- | --- | --- |
| {E,K} | 4 | Yes |
| {E,M} | 2 | No |
| {E,O} | 3 | Yes |
| {E,Y} | 2 | No |
| {K,M} | 3 | Yes |
| {K,O} | 3 | Yes |
| {K,Y} | 3 | Yes |
| {M,O} | 1 | No |
| {M,Y} | 2 | No |
| {O,Y} | 2 | No |

**C3 counts and L3 result**

| Candidate | Count | Frequent |
| --- | --- | --- |
| {E,K,O} | 3 | Yes |

Frequent singles are E, K, M, O, and Y. Frequent pairs are EK, EO, KM, KO, and KY. The only frequent triple is EKO.

This gives **11 frequent sets**. For example, K→E has confidence `4/5=80 percent`, so equality with the threshold passes.

All accepted rules are:

| Rule | Support | Confidence |
| --- | --- | --- |
| {E} → {K} | 80% | 100% |
| {K} → {E} | 80% | 80% |
| {O} → {E} | 60% | 100% |
| {M} → {K} | 60% | 100% |
| {O} → {K} | 60% | 100% |
| {Y} → {K} | 60% | 100% |
| {O} → {E,K} | 60% | 100% |
| {E,O} → {K} | 60% | 100% |
| {K,O} → {E} | 60% | 100% |

### December 2025 {#december-2025}

| TID | Items |
| --- | --- |
| T1 | {A,B,C} |
| T2 | {A,C} |
| T3 | {B,C} |
| T4 | {A,B,C} |

Minimum support is 50 percent. Required count is `ceiling(4*0.5)=2`.

**C1 counts and L1 result**

| Candidate | Count | Frequent |
| --- | --- | --- |
| {A} | 3 | Yes |
| {B} | 3 | Yes |
| {C} | 4 | Yes |

**C2 counts and L2 result**

| Candidate | Count | Frequent |
| --- | --- | --- |
| {A,B} | 2 | Yes |
| {A,C} | 3 | Yes |
| {B,C} | 3 | Yes |

**C3 counts and L3 result**

| Candidate | Count | Frequent |
| --- | --- | --- |
| {A,B,C} | 2 | Yes |

All seven possible nonempty sets over A, B, and C are frequent. ABC has count two and support 50 percent.

No confidence threshold is given. Report the seven frequent sets without inventing an extra rule cutoff.

### Common mistakes {#common-mistakes}

Do not round a support count down. Do not count a repeated item twice within one Boolean basket. Do not treat confidence as support. Do not stop after pairs if triples can still be frequent.

Use the same item names and transaction list as the question. Do not carry counts from one old-paper table into another.

**For 10 to 15 marks:** Write the data and thresholds, show each candidate and frequent level, explain pruning, list every frequent set, then calculate the requested rules with correct denominators.

## Answer 4 Improving Apriori and other frequent pattern methods {#answer-4-improving-apriori-and-other-frequent-pattern-methods}

**Study next:** Directly asked in November 2022 and May 2024.

**Question:** Explain ways to improve Apriori and alternative methods for finding frequent itemsets.

### Why improvement is needed {#why-improvement-is-needed}

Apriori may create too many candidates and repeatedly read a large database. Improvements aim to reduce candidates, scans, memory use, or repeated counting.

Correctness still matters. A faster method should not silently miss valid frequent sets when an exact answer is required.

### Hash-based pruning {#hash-based-pruning}

A hash method puts candidate information into buckets. If a bucket's total possible count is below support, candidates in that bucket cannot qualify.

The bucket rule must safely bound candidate support. Hash collisions alone are not proof that a candidate is frequent.

### Transaction reduction {#transaction-reduction}

A transaction that cannot contain any required frequent pattern at the current level may be removed from later counting under the method's safe rule.

For example, a basket too short to contain a candidate triple cannot contribute to triple support.

### Partitioning {#partitioning}

Split data into partitions. Find suitable local frequent candidates and check their global counts.

With proportional support thresholds, a globally frequent set must be frequent in at least one partition. This helps generate a smaller set for final checking.

### Sampling {#sampling}

Mine a sample first. This can reduce work, but a sample may miss patterns. An exact approach needs a suitable verification or recovery step rather than assuming the sample result is complete.

### Dynamic counting {#dynamic-counting}

Some methods add candidates while scanning and count them over controlled parts of the data. They need careful tracking so every candidate gets a valid total.

### FP growth {#fp-growth}

FP-growth stores frequent-item information in a compact prefix tree called an FP-tree. Shared basket prefixes reuse parts of the tree.

The method grows patterns through conditional databases or trees. It avoids Apriori's large explicit candidate-generation style.

It can be effective for many patterns, but the tree and conditional work can still be costly. It is not guaranteed to be fastest for every data set.

### Vertical methods such as Eclat {#vertical-methods-such-as-eclat}

A vertical representation keeps the transaction IDs containing each item. Intersecting ID sets gives the transactions containing combined items.

For example, A appears in {1,2,4} and B in {1,3,4}. AB appears in the intersection {1,4}, so its support count is two.

### Comparison {#comparison}

| Method | Main idea |
| --- | --- |
| Apriori | Generate, prune, and count candidates level by level |
| FP growth | Grow patterns using compressed prefix information |
| Eclat-style method | Combine vertical transaction-ID sets |

Choose based on data density, pattern lengths, memory, and required output. Fair comparisons must use the same support definition and result requirements.

**For 10 to 15 marks:** Explain the bottlenecks, give at least four safe improvements, describe FP-growth and vertical methods, and compare their main ideas.

Reference for FP-growth: [Han, Pei, and Yin's original paper](https://www.cs.sfu.ca/~jpei/publications/sigmod00.pdf).

## Answer 5 Multilevel multidimensional and constrained rules {#answer-5-multilevel-multidimensional-and-constrained-rules}

**Study first:** Constraint-based mining appears in 3 papers. Multilevel rules appear in 2 papers.

**Question:** Explain multilevel and constraint-based association mining. How can redundant rules be checked?

### Multilevel rules {#multilevel-rules}

Multilevel mining uses a concept hierarchy. It can find broad and detailed item relations.

```text
Food
 ├── Dairy → Milk → Brand A milk
 └── Bakery → Bread → Wholegrain bread
```

A broad rule may be Dairy→Bakery. A lower-level rule may be Brand A milk→Wholegrain bread.

More detailed items are often less common. Some methods use lower support thresholds at deeper levels. If thresholds differ, ordinary one-threshold pruning must be adapted correctly.

### Redundant multilevel rules {#redundant-multilevel-rules}

A detailed rule may add little beyond a broad rule. Compare its support, confidence, and usefulness with the suitable ancestor rule.

For example, if a brand-level rule has almost the same pattern as its category rule and adds no useful distinction, it may be treated as redundant under a stated criterion.

Do not declare every child rule redundant automatically. The detailed rule may have a very different confidence or matter to a specific task.

### Multidimensional rules {#multidimensional-rules}

These involve several attributes or predicates, not only purchase items.

```text
AgeBand=20_to_29 AND City=Bhopal → Buys=Camera
```

Age band, city, and purchase are different descriptive dimensions. Numeric fields may be discretized into suitable intervals first.

The chosen intervals affect the rule. Report them rather than hide them.

### Constraint based mining {#constraint-based-mining}

A constraint limits the patterns the user wants. Examples are:

- The rule must involve a chosen item.
- The right side must be a product from a category.
- Support and confidence must meet thresholds.
- Itemsets must have a stated length.
- An aggregate, such as total price, must meet a rule.

Using constraints during search can avoid generating many unwanted patterns. Filtering only at the end may waste work.

### Safe pruning example {#safe-pruning-example}

Suppose item prices are nonnegative and we want a set with total price at most 100. Once a set exceeds 100, adding more items cannot reduce its total. That branch can be pruned.

This reasoning depends on nonnegative prices and the stated sum constraint. A different measure may not support the same pruning.

A constraint that remains true when items are added is called monotone. One whose failure remains a failure when items are added supports anti-monotone pruning. Support's usual downward-closure rule is a key example of the latter structure.

### Benefits and limits {#benefits-and-limits-1}

These forms make rules more relevant and let users choose abstraction levels. But very detailed filters may hide useful patterns. Complex constraints and several thresholds need careful algorithms.

**For 10 to 15 marks:** Draw a hierarchy, explain two rule levels and redundancy checks, give a multidimensional example, list constraint types, and show a safe pruning example.
