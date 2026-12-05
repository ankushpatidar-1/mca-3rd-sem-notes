---
title: "Unit 5 Classification Clustering and Uses"
sidebar_label: "Unit 5: Classification Clustering and Uses"
---

Study classification and clustering as different tasks. Then learn the main methods and their evaluation. The last answer covers applications, tools, and trends.

## Answer 1 Classification prediction and evaluation {#answer-1-classification-prediction-and-evaluation}

**Study first:** Classification, prediction, or evaluation appears in 5 papers. Clustering comparisons are directly asked in November 2023.

**Question:** Explain classification and prediction. Compare classification with clustering and give evaluation criteria.

### Meaning {#meaning}

Classification learns from labelled examples and predicts a class. Examples are spam or not spam, and pass or fail.

In the usual classification-versus-prediction exam comparison, prediction means estimating a number, such as next month's sales. In wider usage, class prediction is also called prediction, so state the intended meaning.

### Basic process {#basic-process}

Prepare suitable data. Split it into training and test parts, with validation when tuning. Learn a model from training data. Choose settings using validation data. Check final performance on held-out test cases.

The test examples must be suitable for the real task. Repeated records or future information leaking into training can make the test too easy.

### Classification and clustering {#classification-and-clustering}

| Point | Classification | Clustering |
| --- | --- | --- |
| Labels supplied for learning | Yes | No group labels |
| Aim | Predict a known class | Discover groups |
| Example | Spam classifier | Customer groups |
| Check | Compare with true labels | Study group quality and usefulness |

A cluster is not automatically a correct class. A useful group may need a human description after it is found.

### Common classification methods {#common-classification-methods}

Decision trees use feature tests. Naive Bayes uses class probability scores. K nearest neighbour uses nearby labelled cases. Neural networks learn connected calculations.

For a question asking any two methods, use the full tree and Bayes answers below, or KNN if preferred.

### Confusion matrix terms {#confusion-matrix-terms}

For one chosen positive class:

- TP: positive cases correctly predicted positive.
- TN: negative cases correctly predicted negative.
- FP: negative cases wrongly predicted positive.
- FN: positive cases wrongly predicted negative.

```text
Accuracy = (TP+TN)/(TP+TN+FP+FN)
Precision = TP/(TP+FP)
Recall = TP/(TP+FN)
F1 = 2*TP/(2*TP+FP+FN)
```

If a denominator is zero, the evaluation tool needs a stated handling rule.

### Worked example {#worked-example}

Let TP=40, TN=45, FP=5, and FN=10.

Accuracy is 85 percent. Precision is `40/45=88.89 percent`. Recall is `40/50=80 percent`. F1 is `80/95=84.21 percent`.

Accuracy alone can mislead on uneven classes. If 99 percent of examples are negative, always saying negative gets 99 percent accuracy but finds none of the positives.

### Numeric prediction errors {#numeric-prediction-errors}

MAE averages absolute errors. RMSE is the square root of average squared errors. They measure different error emphasis; large errors affect RMSE more strongly.

For errors -2, 0, and 2, MAE is `4/3=1.3333`. RMSE is `sqrt(8/3)=1.6330`.

### Other criteria {#other-criteria}

Also compare training and prediction speed, scalability, robustness to noise, and interpretability. Interpretability means how easily people understand the result.

No single score answers every need. Choose criteria for the task and compare methods on the same suitable data.

**For 10 to 15 marks:** Define the tasks, give the workflow and comparison, explain methods, calculate evaluation measures, and discuss speed, robustness, scale, and interpretation.

## Answer 2 Decision trees and Gini index {#answer-2-decision-trees-and-gini-index}

**Study next:** Decision trees or Gini appear in November 2023 and December 2024.

**Question:** Explain decision tree induction and Gini index with an example.

### Meaning {#meaning-1}

A decision tree predicts by following tests from a root to a leaf. The root is the first test. A branch is a test result. A leaf gives a class or numeric prediction.

**Induction** means learning the tree from examples rather than writing every branch by hand.

### Learning steps {#learning-steps}

1. Put the training examples at the root.
2. Choose a useful feature test.
3. Split the examples by the test result.
4. Repeat in each child group.
5. Stop when a group is pure, too small, or meets another stopping rule.
6. Give each leaf a suitable prediction.
7. Prune or limit the tree to control overfitting.

A pure group has examples from only one class.

### Gini index {#gini-index}

For class proportions p_i:

```text
Gini(group) = 1 - sum(p_i^2)
```

Zero means a pure group. A mixed group has a higher value. For a binary group with half in each class, Gini is 0.5.

For a split, use the size-weighted average of child impurities. A useful split reduces impurity.

### Worked example {#worked-example-1}

Use this small teaching data set:

| Weather | Go out |
| --- | --- |
| Sunny | No |
| Sunny | No |
| Rainy | Yes |
| Rainy | Yes |
| Cloudy | Yes |
| Cloudy | Yes |

The parent has four Yes and two No cases.

```text
Gini(parent) = 1-(4/6)^2-(2/6)^2
             = 4/9 ≈ 0.4444
```

Test whether Weather is Sunny. The true group has two No cases and Gini zero. The other group has four Yes cases and Gini zero. Weighted child Gini is zero.

The decrease is 0.4444.

```text
          Weather is Sunny?
             /        \
           Yes         No
        predict No  predict Yes
```

This is a pattern in the teaching table. It is not a general rule about people's real weather choices.

### Other split measures {#other-split-measures}

Information gain uses entropy reduction. Gain ratio adjusts information gain by a split-information term. Different tree methods use different choices and stopping rules.

Do not state that every decision tree must use Gini.

### Benefits and limits {#benefits-and-limits}

Trees are easy to draw and turn into IF THEN rules. They can handle nonlinear decision regions and mixed kinds of features with suitable handling.

Deep trees can memorise training noise. Small data changes may alter a tree. Greedy split choice does not guarantee the globally best tree.

Pruning, minimum group sizes, and depth limits can help. Use validation or a suitable model-selection method rather than tuning repeatedly on the final test set.

**For 10 to 15 marks:** Define tree parts, give learning steps, state Gini, solve the split, draw the tree, and discuss alternative measures, pruning, benefits, and limits.

## Answer 3 Naive Bayes classification {#answer-3-naive-bayes-classification}

**Study next:** Directly asked in November 2023 Q6a. It is also a suitable method for the December 2025 two-method question.

**Question:** Explain Naive Bayes with a worked example.

### Meaning {#meaning-2}

Naive Bayes predicts a class using Bayes's rule and a simplifying assumption. Features are treated as independent of each other when the class is known.

This is **conditional independence**. It does not mean every feature is independent across the whole data set.

### Formula {#formula}

For features x1 to xn and class C:

```text
score(C) = P(C) * product over i of P(xi|C)
```

The class with the largest score is selected. To get posterior probabilities across the model's classes, normalise the scores by their sum.

P(C) is the prior class probability. P(xi|C) is the feature likelihood within that class.

### Training steps {#training-steps}

1. Count examples in each class.
2. Estimate class priors.
3. Estimate feature probabilities within classes.
4. Apply suitable smoothing when needed.
5. Calculate class scores for a new case.
6. Choose the largest score and evaluate on new data.

Different data types use different likelihood models. Binary features may use Bernoulli probabilities. Count features and continuous features need suitable forms.

### Worked example {#worked-example-2}

There are ten labelled emails: four spam and six not spam. We observe two yes/no features: Offer and Link.

| Feature present | Spam count out of 4 | Not spam count out of 6 |
| --- | --- | --- |
| Offer | 3 | 1 |
| Link | 2 | 2 |

Classify a new email containing both Offer and Link.

```text
Spam score = (4/10)*(3/4)*(2/4) = 0.15
Not-spam score = (6/10)*(1/6)*(2/6) = 0.033333...
```

Spam has the higher score. Normalising gives spam probability `0.15/(0.15+0.033333...)=0.81818`, under this fitted model.

This is the model's answer, not proof that the email is truly spam.

### Zero counts and smoothing {#zero-counts-and-smoothing}

If a feature likelihood is estimated as zero, it can make the whole class score zero. Additive smoothing adds a small amount to counts and adjusts the denominator.

For a binary feature, add-one smoothing uses `(count+1)/(class_count+2)`. Other models have different category counts in their denominator.

### Benefits and limits {#benefits-and-limits-1}

Naive Bayes is simple, often fast, and useful for tasks such as text classification. It can work reasonably even when independence is only approximate.

But strongly related features can distort probability estimates. A poor likelihood form can also hurt. Use class-sensitive evaluation, especially with uneven class sizes.

**For 10 to 15 marks:** Define the model and assumption, give formula and training steps, solve both class scores, explain normalisation and smoothing, and discuss uses and limits.

## Answer 4 K nearest neighbour classification {#answer-4-k-nearest-neighbour-classification}

**Study next:** Directly asked in June 2025 Q7a.

**Question:** Explain KNN classification with an example.

### Meaning {#meaning-3}

K nearest neighbour, or **KNN**, predicts from nearby labelled training examples. K is the number of neighbours used.

It usually stores training cases rather than learning one simple global boundary in advance. This is often called a lazy learning method.

### Steps {#steps}

1. Choose K and a suitable distance.
2. Prepare and scale features when needed.
3. Calculate distance from the new case to training cases.
4. Select the K nearest cases.
5. Vote using their labels.
6. Return the winning class under a stated tie rule.

A distance-weighted version gives closer neighbours more influence instead of using equal votes.

### Distance {#distance}

For one number, distance is the absolute difference. For numeric vectors, Euclidean distance is the square root of summed squared coordinate differences.

Categorical fields need suitable treatment. Assigning arbitrary numeric codes does not make their numeric gaps meaningful.

### Worked example {#worked-example-3}

Training data have one numeric feature:

| Value | Class |
| --- | --- |
| 1 | A |
| 2 | A |
| 4 | B |
| 6 | B |
| 8 | B |

The query is three and K=3.

Distances are two, one, one, three, and five. The nearest three values are 2(A), 4(B), and 1(A). A has two votes and B has one, so the answer is A.

For K=1, the nearest distance is tied between two and four. A tie rule is required. Do not claim the answer is uniquely determined without one.

### Choosing K {#choosing-k}

A very small K can follow noise. A larger K smooths decisions but may ignore a small local group. Choose using suitable validation data.

Using an odd K can reduce two-class vote ties, but it does not remove every distance or multiclass tie.

### Scaling and missing values {#scaling-and-missing-values}

If one feature ranges in thousands and another in small fractions, the first can dominate Euclidean distance. Fit scaling on training data and apply the saved rule to the query.

Missing values also need a stated strategy. Do not calculate an ordinary distance through an undefined value.

### Benefits and limits {#benefits-and-limits-2}

KNN is easy to understand and can form flexible decision regions. Adding new training cases is straightforward.

But prediction may require many distance calculations. Storage can be large. Irrelevant features and high-dimensional distances can make neighbours less useful.

**For 10 to 15 marks:** Define KNN, give steps and distance, solve the voting example, explain ties and K choice, and discuss scaling, benefits, and limits.

## Answer 5 Cluster analysis major methods and K means {#answer-5-cluster-analysis-major-methods-and-k-means}

**Study first:** Clustering is named in all 6 papers. K-means is directly asked in December 2024.

**Question:** Define clustering and explain major methods with an example.

### Meaning {#meaning-4}

Clustering groups cases so that members of a group are similar under a chosen rule. Different groups should be suitably distinct.

No correct group labels are supplied for ordinary unsupervised clustering. The chosen features, distances, and settings strongly affect the result.

### Major method groups {#major-method-groups}

| Method group | Main idea | Example |
| --- | --- | --- |
| Partitioning | Divide into a chosen number of groups | K-means, K-medoids |
| Hierarchical | Build nested groups | Agglomerative clustering |
| Density based | Find dense areas separated by sparse ones | DBSCAN |
| Grid based | Work with cells in a divided space | Grid summaries |
| Model based | Fit a model of how groups generate data | Mixture models |

A method suitable for compact numeric groups may not fit curved or uneven-density groups.

### K means {#k-means}

K-means uses the mean of each group as its centre.

1. Choose K and initial centres.
2. Assign every point to its nearest centre.
3. Recompute each centre as its group mean.
4. Repeat until stable or a stopping rule is met.

### Small worked example {#small-worked-example}

Data are `{1,2,8,9}`, K=2, initial centres one and eight.

| Round | Groups | New centres |
| --- | --- | --- |
| 1 | {1,2} and {8,9} | 1.5 and 8.5 |
| 2 | {1,2} and {8,9} | 1.5 and 8.5 |

The second round does not change the groups, so stop. The total squared distance is `0.25+0.25+0.25+0.25=1`.

Initial centres can lead to different local results. Trying several starts can help. K-means can be sensitive to outliers and is mainly suited to its numeric mean-and-distance objective.

K-medoids uses actual data points as group representatives. This can make it less sensitive to some extreme values, though behaviour depends on the method and distance.

### Density based method {#density-based-method}

DBSCAN uses a neighbourhood radius epsilon and a minimum point count. Under the usual convention here, the point itself is included in that count.

A core point has enough neighbours. Border points are near a core but may not have enough neighbours themselves. Other points may be labelled noise.

The method expands groups through density-connected regions. It can find some non-round shapes and does not require K in advance. Radius choice and uneven densities can be difficult.

### Evaluation and uses {#evaluation-and-uses}

Study compactness, separation, stability, and usefulness for the real task. A numerical quality score is not proof that groups have a meaningful interpretation.

Uses include customer grouping, image-region studies, document groups, and exploratory analysis. Scaling and irrelevant fields can change results substantially.

**For 10 to 15 marks:** Define clustering, compare at least four method groups, give K-means steps and its worked table, explain density clustering, and discuss uses and limits.

## Answer 6 Hierarchical clustering {#answer-6-hierarchical-clustering}

**Study next:** Directly asked in June 2025 Q7b. It is also part of major-method questions.

**Question:** Explain hierarchical clustering with an example and diagram.

### Meaning {#meaning-5}

Hierarchical clustering makes groups at several levels. Small groups sit inside larger groups. The result is often shown by a tree called a **dendrogram**.

A cut through the tree chooses one grouping level. So the same hierarchy can show two broad groups or several small groups.

### Two directions {#two-directions}

**Agglomerative** starts with each point alone and merges groups. It is a bottom-up method.

**Divisive** starts with a broad group and splits it. It is a top-down method.

They do not always produce the same hierarchy.

### Agglomerative steps {#agglomerative-steps}

1. Start with one cluster per point.
2. Calculate distances between clusters.
3. Merge the closest pair.
4. Update cluster distances under the chosen rule.
5. Repeat until one group or another stopping condition remains.
6. Choose a useful cut level.

### Linkage rules {#linkage-rules}

| Rule | Distance between two groups |
| --- | --- |
| Single linkage | Closest pair of points |
| Complete linkage | Farthest pair of points |
| Average linkage | Average over cross-group point pairs |

Ward-style merging uses a different objective based on increase in within-group squared variation. It should not be described as just another arbitrary pair distance without that objective.

### Worked example {#worked-example-4}

Use points 1, 2, 8, and 9 on a line. Choose single linkage. There are two equal closest pairs: {1,2} and {8,9}. Either may merge first; state a tie rule.

Both pairs merge at distance one. The distance between the two resulting groups is the nearest cross-pair distance, `8-2=6`.

```text
             {1,2,8,9}   merge distance 6
              /     \
          {1,2}     {8,9}  merge distance 1
          /  \       /  \
         1    2     8    9
```

Cut between distance one and six to get two groups.

### Benefits {#benefits}

A dendrogram makes nested structure visible. We can choose the number of clusters after building the tree rather than fixing K before the first merge.

The method can use a suitable chosen distance and linkage. Its result gives more than one flat grouping.

### Limits {#limits}

Early merges are usually not undone in basic agglomerative clustering. A poor early choice can affect later levels.

Different linkages give different results. Single linkage can create long chains. Many basic implementations need substantial time and memory for pairwise information.

### Choosing a result {#choosing-a-result}

Use the task, distance scale, tree, and stability checks. A visually large gap can suggest a cut, but it is not a universal proof of the correct number of groups.

**For 10 to 15 marks:** Define hierarchy and dendrogram, compare both directions, give steps and linkage rules, solve the four-point example, and discuss benefits and limits.

## Answer 7 Applications tools and data mining trends {#answer-7-applications-tools-and-data-mining-trends}

**Study first:** Applications appear in 4 papers. Tools are directly asked in November 2022. Trends are named in December 2025.

**Question:** Explain uses of data mining and available tools. Give a finance-sector example.

### Main applications {#main-applications}

| Field | Example task | Suitable idea |
| --- | --- | --- |
| Retail | Find co-purchases | Association rules |
| Manufacturing | Flag unusual sensor patterns | Outlier analysis |
| Education | Estimate marks or identify support needs | Prediction and classification |
| Web and text | Group related documents | Text features and clustering |
| Finance | Rank unusual transactions for review | Classification or anomaly scores |
| Science | Find related observations | Clustering and pattern discovery |

A model should support the actual goal. A high pattern count alone is not a useful business result.

### Indian finance example {#indian-finance-example}

For a general bank example, collect suitable transaction records and define a task such as unusual-transaction review.

Prepare time, amount, channel, and relevant behaviour features. Remove incorrect repeats and make units consistent. Train or configure a model using suitable historical records. Test on later held-out data when time order matters.

Rank cases for review and measure missed unusual cases as well as false alarms. Human review can check the flagged cases. A high score is not proof that a transaction is wrong.

The exact features and checks depend on the bank and the chosen task.

### Tools {#tools}

**Weka** is a Java-based machine-learning and data-mining workbench. It provides preparation, classification, regression, clustering, association, and visualisation tools.

**KNIME Analytics Platform** supports visual workflows for accessing, transforming, analysing, and showing data. Its node-based flow helps users see each processing step.

**Python with suitable libraries** supports program-based data preparation and modelling. A program gives flexibility, but users must choose and check the actual methods.

**R** provides statistical and data-analysis tools. Database SQL tools also help select, join, aggregate, and prepare data before mining.

These are examples, not a ranking. Version, data size, supported methods, and the user's skills affect the choice.

### Common workflow {#common-workflow}

```text
Data access → preparation → model or pattern method
            → evaluation → explanation → use and monitoring
```

Save the preparation rules as well as the fitted model. Repeating only the final classifier on differently prepared data can produce wrong results.

### Trends to discuss {#trends-to-discuss}

Useful study themes include large-scale mining, streaming data, text and graph data, integration with machine learning, explainable results, and monitoring changing patterns.

A **data stream** keeps arriving over time. **Concept drift** means the relation being learned changes. A method that worked on old records may then need updating.

Avoid inventing a latest market share or claiming one tool is best. Explain the technical direction and its reason.

### Limits {#limits-1}

Data quality, incomplete coverage, changing behaviour, computation, and understandable outputs remain important. Check whether a result leads to a useful action and how errors affect users.

**For 10 to 15 marks:** Give applications with suitable methods, explain the finance workflow, compare tools by purpose, describe key trends, and discuss evaluation and limits.

Tool references: [Weka's university developers](https://www.waikato.ac.nz/research/institutes-centres-entities/institutes/artificial-intelligence-institute/research/software/) and [KNIME Analytics Platform](https://www.knime.com/knime-analytics-platform).
