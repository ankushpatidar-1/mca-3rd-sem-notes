---
title: "Unit 1 ML Basics and Data"
sidebar_label: "Unit 1: ML Basics and Data"
---

Start with the meaning of ML. Then learn learning types, data preparation, and the worked K-means questions. The counts are in [01 Important Topics and Repeated Questions](./important-topics.md).

## Answer 1 ML meaning scope benefits and issues {#answer-1-ml-meaning-scope-benefits-and-issues}

**Study first:** Asked in all 3 papers.

**Question:** Define machine learning. Explain its scope, good points, limits, and main issues.

### Meaning {#meaning}

**Machine learning**, or **ML**, uses examples to learn patterns for a task. It applies the learned pattern to new cases.

A **model** is the learned rule or calculation. **Training** adjusts it. A **prediction** is its answer.

Past house details and prices may help predict a new price. People still select data and methods and check results.

Source: [eStudyHindi: Machine learning and its types](https://estudyhindi.com/2026/04/23/machine-learning-kya-hai-hindi/).

### Main tasks {#main-tasks}

| Task | Easy meaning | Example |
| --- | --- | --- |
| Regression | Predict a number | House price |
| Classification | Predict a class | Spam or not spam |
| Clustering | Group similar cases | Customer groups |
| Pattern detection | Find useful repeated structure | Similar picture features |
| Decision learning | Improve action choices from rewards | A game agent |

### Normal working steps {#normal-working-steps}

```text
Choose task → collect data → prepare data → train → check → use on new cases
```

The input details are called **features**. The wanted answer, when supplied, is called a **label**. For a price task, features may be area and rooms. The label is the known price.

### Scope and benefits {#scope-and-benefits}

ML is used in pictures, speech, language, recommendations, and fault detection. It can process many examples and find relations that are hard to state as simple rules.

A trained model can give quick answers. Some systems can be retrained when useful new data becomes available. ML can help people make decisions and reduce repeated work.

### Limits and issues {#limits-and-issues}

1. Poor or wrong data can produce poor results.
2. A model may fit old examples but fail on new ones.
3. Some methods need much data, time, and memory.
4. A result can be hard to explain.
5. Training data may not represent all cases fairly.
6. Real input patterns can change after training.
7. An average test score may hide failures on important cases.

**Overfitting** means fitting training examples too closely and doing poorly on new examples. **Underfitting** means the model is too simple or poorly trained to learn the useful pattern.

### Main viewpoints {#main-viewpoints}

We can view ML as learning a function, finding patterns in data, or improving a decision process. Statistics helps measure uncertainty. Optimisation helps adjust model values to reduce error.

No model is best for every problem. Choose the method and checks to fit the task.

**For 10 to 15 marks:** Give the meaning and example, explain tasks and workflow, then discuss scope, benefits, and at least six issues.

## Answer 2 Learning types models regression and classification {#answer-2-learning-types-models-regression-and-classification}

**Study next:** Supervised versus unsupervised appears in 2 papers. Models and regression versus classification each appear once.

**Question:** Compare learning types and explain common model tasks.

### Supervised learning {#supervised-learning}

**Supervised learning** trains on examples with target answers, called **labels**. It learns a link from input to answer.

For example, labelled emails teach a model to predict spam or not spam.

Source: [eStudyHindi: Machine learning and its types](https://estudyhindi.com/2026/04/23/machine-learning-kya-hai-hindi/).

### Unsupervised learning {#unsupervised-learning}

**Unsupervised learning** finds structure without given task labels. Clustering is one example: it groups similar customers.

We still check whether groups help our task. A group number has no automatic real-world meaning.

Source: [eStudyHindi: Machine learning and its types](https://estudyhindi.com/2026/04/23/machine-learning-kya-hai-hindi/).

### Comparison {#comparison}

| Point | Supervised | Unsupervised |
| --- | --- | --- |
| Given answers | Yes | No task labels |
| Main aim | Predict the answer | Find structure |
| Examples | Regression, classification | Clustering, some feature learning |
| Typical check | Compare with true answers | Check structure and usefulness |

Reinforcement learning is another type. It learns actions through rewards from interaction. Unit 4 explains it fully.

### Regression and classification {#regression-and-classification}

Both tasks can learn from labelled examples, but their wanted outputs differ.

| Point | Regression | Classification |
| --- | --- | --- |
| Answer | A numeric amount | A category |
| Example | Next month's sales total | Sale likely or unlikely |
| Simple model | Linear regression | Logistic regression |
| Common check | Size of numeric errors | Correct classes and class-specific errors |

In regression, **independent variables** are input details. The **dependent variable** is the target.

Despite its name, logistic regression is commonly used for classification. A predicted probability does not make the task ordinary numeric regression.

Source: [eStudyHindi: Regression in machine learning](https://estudyhindi.com/2022/08/17/regression-machine-learning-hindi/).

### Model families {#model-families}

A linear model uses a weighted sum of inputs. A tree makes decisions using tests. A neural network combines layers of calculations. A neighbour method compares a new case with stored examples. An SVM finds a useful separating boundary.

These are model families. They are different from the learning setup. For example, a neural network can be used in several learning setups.

### Worked task choice {#worked-task-choice}

If we have past marks and want the next exam score, it is regression. If we want pass or fail, it is classification. If we want to group students by study patterns without labels, it is clustering.

The same input data can support different tasks, but the output and evaluation must match the chosen task.

**For 10 to 15 marks:** Define both learning types, compare them, explain regression and classification, give model families, and work through task examples.

## Answer 3 Hypothesis function hypothesis space and inductive bias {#answer-3-hypothesis-function-hypothesis-space-and-inductive-bias}

**Study next:** Asked in November 2023 Q1b.

**Question:** Explain hypothesis space and inductive bias with examples.

### Meaning {#meaning-1}

A **hypothesis** is a possible model that maps input to an answer. A **hypothesis function** is that model written as a function.

For one input, a linear model is:

```text
h(x) = w*x + b
```

x is the input, w is a weight, and b is an added value. Different w and b values give different possible models.

### Hypothesis space {#hypothesis-space}

The hypothesis space is the set of models the learner is allowed to choose from.

If we allow only straight lines, the space contains straight-line models. If we allow deep trees, it contains many different decision trees.

A larger space can fit more patterns. But it can also make learning harder and increase overfitting. A small space may miss the real pattern.

### Example {#example}

Suppose the examples are `(1,2)`, `(2,4)`, and `(3,6)`. One possible hypothesis is `h(x)=2x`.

But other functions can also match these three points and behave differently elsewhere. The examples alone do not settle every answer for a new x.

This is why the learner needs assumptions.

### Inductive bias {#inductive-bias}

An **inductive bias** is the set of assumptions that helps a learner choose and generalise.

Examples include preferring a simpler model, assuming nearby points have similar outputs, or limiting the model to linear functions.

A nearest-neighbour method assumes nearby examples are useful. A simple linear model assumes a straight-line relation is a useful starting form.

The word bias here does not always mean unfair treatment. It names learning assumptions. Unfair data bias is a related but different issue.

### Why needed {#why-needed}

With a finite number of examples, many rules may fit. Bias helps choose a rule and predict unseen cases.

A good bias matches the task and saves data or work. A poor bias can cause systematic errors. For example, a straight line may fail when the real relation is strongly curved.

### Training and testing {#training-and-testing}

Training chooses a model from the allowed space. Validation helps choose settings. Testing estimates how well the chosen method works on unseen data.

**Hypothesis testing** in statistics is a different term. It checks a statistical claim using evidence and a stated test. It should not be confused with simply choosing an ML hypothesis function.

**For 10 to 15 marks:** Define the three terms, give the line example, explain why assumptions are needed, and compare the benefits and risks of narrow and broad model spaces.

## Answer 4 Data preparation normalization and data splits {#answer-4-data-preparation-normalization-and-data-splits}

**Study next:** Normalization appears in 2 papers. Training versus testing appears in May 2024.

**Question:** Explain data preparation and normalization. Compare training and testing data.

### Meaning {#meaning-2}

**Data preparation** makes collected data ready for learning. Check missing values, wrong entries, repeated records, and inconsistent formats.

A **data set** is a group of examples. A **feature** is one input detail, such as attendance. The preparation rule must suit the data and task.

Source: [eStudyHindi: Data preprocessing](https://estudyhindi.com/2019/07/30/data-preprocessing-in-hindi/).

### Preparation steps {#preparation-steps}

1. Remove accidental repeated records when needed.
2. Check wrong or impossible values.
3. Handle missing values using a suitable rule.
4. Turn categories into a usable form.
5. Scale number features when the model needs it.
6. Split data and avoid information leaking between the parts.

Missing values may be filled using a training-data statistic or a separate missing category. There is no one correct rule for every data set.

### Min max scaling {#min-max-scaling}

This often moves a feature into the range zero to one:

```text
scaled x = (x - minimum) / (maximum - minimum)
```

For training values 2, 4, and 6, the results are 0, 0.5, and 1. If all values are the same, the denominator is zero. The implementation needs a rule for that case.

### Standardisation {#standardisation}

```text
z = (x - mean) / standard deviation
```

The mean is the average. The standard deviation measures spread. This form centres and rescales data. It is different from forcing all values into zero to one.

Scaling is useful when distances or gradients depend strongly on feature size. Some tree methods need it less than distance-based models.

### Three data parts {#three-data-parts}

| Part | Main use |
| --- | --- |
| Training | Learn weights or model rules |
| Validation | Choose settings and compare models |
| Test | Final check on held-out examples |

Do not use the final test set again and again to tune settings. That makes it part of the choice process and weakens the final check.

Fit scaling and missing-value rules using training data. Apply the saved rules to validation and test data. Computing them from all data can leak information.

### Data augmentation {#data-augmentation}

Augmentation makes extra training examples by suitable changes. A small image shift may keep its class. But a change that alters the correct label is not automatically valid. Apply task-appropriate rules.

### Example {#example-1}

For a student-mark model, check missing subjects, keep one student's related records together when needed, learn scaling on training records, and test on separate suitable records.

Time-series data often need time-based splitting. Random splitting can give an unrealistically easy test when future information reaches the training process.

**For 10 to 15 marks:** Explain preparation, give both scaling formulas with an example, compare data splits, and discuss leakage and augmentation.

## Answer 5 Data visualization {#answer-5-data-visualization}

**Study next:** Asked in November 2023 and May 2024.

**Question:** Explain data visualization with examples and its role in ML.

### Meaning {#meaning-3}

Data visualization means showing data with charts or diagrams. A picture can make patterns easier to notice than a long list of numbers.

It helps us understand data before training and inspect results after training. It does not prove a cause by itself.

### Useful charts {#useful-charts}

| Chart | Good use | Example |
| --- | --- | --- |
| Bar chart | Compare categories | Students in each course |
| Histogram | Show number ranges and counts | Mark distribution |
| Scatter plot | Compare two numeric features | Study hours and marks |
| Line chart | Show change in order or time | Training loss by epoch |
| Box plot | Show middle, spread, and unusual values | Marks across classes |
| Heatmap | Show a table using colours | A correlation table |

A histogram groups values into bins. A scatter plot draws one point for each example. A line chart should use a meaningful order rather than join unrelated categories blindly.

### Small example {#small-example}

Suppose the data are:

| Study hours | Marks |
| --- | --- |
| 1 | 35 |
| 2 | 45 |
| 3 | 55 |
| 4 | 65 |

A scatter plot puts hours on the horizontal axis and marks on the vertical axis. The points rise together. This suggests a positive relation in these examples.

It does not prove that one extra hour always causes exactly ten more marks. There are only four examples, and other factors can matter.

### Uses before training {#uses-before-training}

Charts help find missing ranges, uneven class counts, unusual values, and strong scale differences. A histogram can show whether values gather near one region or have a long tail.

A class-count bar chart can show imbalance. If one class is very rare, plain overall accuracy may hide poor results on it.

### Uses after training {#uses-after-training}

A loss curve shows whether training error is falling. Comparing training and validation curves can reveal overfitting. A confusion matrix shows which classes are mixed up.

A confusion matrix is a table of actual and predicted classes. Its diagonal contains correct predictions.

### Good practices and limits {#good-practices-and-limits}

Label axes and units. Choose scales carefully. A cut-off axis can exaggerate a small difference. Do not hide important classes or choose only successful examples.

Many dimensions cannot be fully seen in one two-axis plot. A reduced view can help, but it may distort some distances.

**For 10 to 15 marks:** Define visualization, explain at least five charts, describe the sample plot, and discuss uses before and after training plus good practices.

## Answer 6 K means with both old paper problems {#answer-6-k-means-with-both-old-paper-problems}

**Study next:** Asked in November 2023 and May 2024.

**Question:** Explain K-means and solve the given clustering problem.

### Meaning {#meaning-4}

K-means divides data into K groups called clusters. Each group has a centre called a **centroid**. The centroid is the mean of its assigned points.

It is an unsupervised method because no correct group labels are supplied.

### Steps {#steps}

1. Choose K and starting centres.
2. Assign every point to its nearest centre.
3. Replace each centre with the mean of its assigned points.
4. Repeat until assignments or centres stop changing.

For one number x and centre c, Euclidean distance is `abs(x-c)`. In this answer, an exact distance tie goes to the earlier-numbered centre. Other clear tie rules are possible.

K-means tries to reduce the sum of squared distances to the assigned centres. It can stop at a local solution rather than the best grouping across all starts.

The tables round displayed centres to four decimal places. Assignments use the unrounded values.

### November 2023 problem {#november-2023-problem}

Data: `{5,11,19,27,23,25,6,18,2,8,10,12,31,29,4}`. K=3.

The paper gives no starting centres. We choose the first three values: 5, 11, and 19. State this choice in the exam.

| Round | Centres before assignment | Groups after assignment | New centres |
| --- | --- | --- | --- |
| 1 | 5, 11, 19 | C1={5, 6, 2, 8, 4}; C2={11, 10, 12}; C3={19, 27, 23, 25, 18, 31, 29} | 5, 11, 24.5714 |
| 2 | 5, 11, 24.5714 | C1={5, 6, 2, 8, 4}; C2={11, 10, 12}; C3={19, 27, 23, 25, 18, 31, 29} | 5, 11, 24.5714 |

The final groups are `{2,4,5,6,8}`, `{10,11,12}`, and `{18,19,23,25,27,29,31}`.

Their centres are 5, 11, and `172/7 = 24.5714`. In the second assignment round, the groups stay the same, so the process stops.

Different starting centres can produce different valid final groups. Do not claim that this is the only possible K-means result when starts are not fixed.

### May 2024 problem {#may-2024-problem}

The scan has unclear separators. We read it as nine whole numbers: `{2,4,10,12,3,20,30,11,25}`. Starting centres are 2 and 4. If the intended values are decimals, the calculation changes.

| Round | Centres before assignment | Groups after assignment | New centres |
| --- | --- | --- | --- |
| 1 | 2, 4 | C1={2, 3}; C2={4, 10, 12, 20, 30, 11, 25} | 2.5, 16 |
| 2 | 2.5, 16 | C1={2, 4, 3}; C2={10, 12, 20, 30, 11, 25} | 3, 18 |
| 3 | 3, 18 | C1={2, 4, 10, 3}; C2={12, 20, 30, 11, 25} | 4.75, 19.6 |
| 4 | 4.75, 19.6 | C1={2, 4, 10, 12, 3, 11}; C2={20, 30, 25} | 7, 25 |
| 5 | 7, 25 | C1={2, 4, 10, 12, 3, 11}; C2={20, 30, 25} | 7, 25 |

The final groups are `{2,3,4,10,11,12}` and `{20,25,30}`. Their centres are `42/6=7` and `75/3=25`.

For example, at centres seven and 25, value 12 has distances five and 13, so it belongs to the first group. Value 20 has distances 13 and five, so it belongs to the second.

### Benefits and limits {#benefits-and-limits}

K-means is simple and can work well for compact number-based groups. But K must be chosen. Starting centres matter. Scaling matters when features use different units. Outliers can pull means strongly.

An empty cluster needs a stated handling rule. Trying several starts and comparing results can help.

**For 10 to 15 marks:** Define cluster and centroid, give the algorithm and distance rule, state starting choices, show all rounds, calculate final means, and give limits.
