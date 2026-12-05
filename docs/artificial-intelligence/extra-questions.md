---
title: "Extra AI questions from old papers"
sidebar_label: "Extra old-paper questions"
---

Read these after the main five units. These questions appeared in the papers, but their exact topic names are not clearly listed in the supplied syllabus. Each has its own count in [01 Important Topics and Repeated Questions](./important-topics.md).

## Answer 1 Dijkstra search {#answer-1-dijkstra-search}

**Asked:** November 2023 Q3a, one paper.

**Question:** Explain Dijkstra's algorithm with an example.

### Meaning {#meaning}

Dijkstra's algorithm finds cheapest paths from a start node when link costs are nonnegative. Nonnegative means zero or greater.

It keeps the best cost found so far for each node. It repeatedly selects the unfinished node with the smallest cost.

A node is a point in the graph. A link joins nodes and has a cost, such as distance.

### Steps {#steps}

1. Give the start cost zero.
2. Give every other node an unknown cost, written as infinity.
3. Choose the unfinished node with smallest known cost.
4. Check its outgoing links.
5. If going through it gives a cheaper cost to a neighbour, update that neighbour.
6. Mark the chosen node finished.
7. Repeat, or stop when the wanted goal is finished.

Updating a cost through a link is called relaxation. The name sounds difficult, but it simply means checking whether the new route is cheaper.

### Example {#example}

Use these directed links:

```text
S→A=1, S→B=4, A→C=2, B→C=1, C→G=3
```

| Selected node | Cost | Main update |
| --- | --- | --- |
| S | 0 | A=1, B=4 |
| A | 1 | C=3 |
| C | 3 | G=6 |
| B | 4 | Route to C costs 5, so keep C=3 |
| G | 6 | Goal finished |

The best route is `S→A→C→G`, with cost six. Keep a parent link when updating a cost so the final route can be read backwards.

### Relation to A star {#relation-to-a-star}

Uniform cost search uses the same lowest-path-cost idea for reaching a goal. A* with `h=0` follows this idea too. A* can add a remaining-cost estimate, while Dijkstra does not need one.

### Benefits and limits {#benefits-and-limits}

It gives correct cheapest-path costs under its nonnegative-cost rule. It does not need a heuristic. But it may check many nodes in directions away from the goal.

The standard method does not work correctly in general with negative-cost links. Memory is needed for costs, parents, and waiting nodes.

**For 10 to 15 marks:** Define the goal and cost rule, write steps, explain updating, trace the table, give the route, and compare with A*.

## Answer 2 Artificial neural networks and the learning networks question {#answer-2-artificial-neural-networks-and-the-learning-networks-question}

**Asked:** ANN in May 2024 Q8a(iii). November 2022 Q3b says “learning networks”, without defining it. These are kept as two separate question groups.

**Question:** Explain ANN and its learning process.

### Meaning {#meaning-1}

An artificial neural network, or **ANN**, is a model made of linked calculation units. These units are often called neurons. The name is inspired by the brain, but an ANN is not a complete model of a human brain.

The links have numbers called **weights**. Learning changes these weights to improve the model's output for a task.

### Main parts {#main-parts}

```text
Input values → hidden units → output values
```

The input layer receives features. A hidden layer makes intermediate calculations. The output layer gives a result, such as a predicted class.

A simple unit calculates a weighted sum, adds a bias, and applies an activation function. A bias is an extra adjustable value. An activation function changes the sum into the unit's output.

```text
sum = w1*x1 + w2*x2 + bias
output = activation(sum)
```

### Small calculation {#small-calculation}

Let x1=1, x2=2, w1=0.5, w2=0.25, and bias=0. Then the sum is `0.5*1 + 0.25*2 = 1`.

If the chosen activation is ReLU, its output is the larger of zero and the sum. So the output is one.

### Learning steps {#learning-steps}

1. Give a training input.
2. Calculate the output.
3. Compare it with the wanted output when labels are available.
4. Measure the error using a loss function.
5. Update weights to reduce loss.
6. Repeat across examples and check performance on separate test data.

Backpropagation calculates how weights affect the loss in many common networks. An update method then uses that information. These are related steps, not exactly the same thing.

### Uses and limits {#uses-and-limits}

ANNs are used in image, speech, and other pattern tasks. But training may need much data and computation. The model can overfit or learn unwanted patterns. Its reasoning may be hard to explain.

### About learning networks {#about-learning-networks}

The old question does not say which network model is intended. A general network-learning answer can discuss nodes, links, changing weights or relations, examples, and error correction. Do not state that the paper definitely names one particular neural model.

**For 10 to 15 marks:** Define ANN, draw layers, explain weights and a unit, show the small calculation, give learning steps, and discuss uses and limits.

## Answer 3 Stages of data processing {#answer-3-stages-of-data-processing}

**Asked:** May 2024 Q5b, one paper.

**Question:** Explain data processing stages with an example.

### Meaning {#meaning-2}

Data processing changes raw data into useful information. Raw data is the original collected material. Information is a result organised for a purpose.

For example, separate student marks are raw data. A result sheet with totals and grades is useful information.

### Main flow {#main-flow}

```text
Collect → prepare → input → process → output → store
```

### Stages {#stages}

**Collection:** get the needed data. For marks, collect each student's subject scores. Choose a reliable source.

**Preparation:** check and clean the data. Remove accidental duplicate records. Check that marks are in the allowed range. Decide what to do with missing values.

**Input:** put the prepared data into the system in the required form. This may mean typing records or reading a file.

**Processing:** apply calculations or rules. Add subject marks, calculate averages, and apply the grade rules.

**Output:** show results in a useful form, such as a table, message, or report.

**Storage:** save data and results so they can be checked or used later.

### Worked example {#worked-example}

| Stage | Result-sheet example |
| --- | --- |
| Collect | Get marks 60, 70, and 80 |
| Prepare | Check all three are valid marks |
| Input | Save the row under the correct roll number |
| Process | Total=210, average=70 |
| Output | Show total and average |
| Store | Save the result file |

### Role in AI {#role-in-ai}

AI often needs prepared examples. Poorly entered or wrongly labelled data can lead to poor learning. The same input rules should be used when preparing new cases for a trained model.

Keep test data separate from fitting steps. Otherwise the test may look better than real performance on new cases.

### Benefits and limits {#benefits-and-limits-1}

Clear stages help find errors and repeat work consistently. But cleaning cannot recover information that was never collected. An incorrect processing rule can still give wrong information from correct inputs.

**For 10 to 15 marks:** Define data and information, draw the flow, explain every stage, give the full example, and discuss quality and its role in AI.

## Answer 4 Expected utility and the utility theorem question {#answer-4-expected-utility-and-the-utility-theorem-question}

**Asked:** May 2024 Q7a, alongside a Bayes classifier question.

**Question:** Define utility and explain choosing an action by expected utility.

### Meaning {#meaning-3}

Utility is a score for how useful or desirable an outcome is to a decision maker. A higher utility means a more preferred outcome.

Probability says how likely an outcome is. Utility says how much it matters. These are different questions.

The paper says “utility theorem” without naming a theorem. A standard AI reading is the expected-utility idea below. Use a different named theorem if your class has specified one.

### Expected utility {#expected-utility}

An action may have several possible outcomes. Multiply each outcome's utility by its probability, then add the results.

```text
EU(action) = sum of P(outcome|action) * U(outcome)
```

Choose the action with the largest expected utility according to the model.

### Example {#example-1}

Action A gives utility ten with probability 0.8 and utility zero with probability 0.2. Action B gives utility seven for sure.

```text
EU(A) = 0.8*10 + 0.2*0 = 8
EU(B) = 1*7 = 7
```

The model chooses A because eight is greater than seven.

Utility is not always the same as money. A decision maker can assign utility to safety, delay, effort, or risk. That choice must be stated rather than silently assumed.

### The theorem idea {#the-theorem-idea}

Under suitable consistency rules for preferences, uncertain choices can be represented by expected utilities. These rules include keeping preferences in a consistent order and handling mixtures of choices consistently.

For example, if A is preferred to B and B to C, preferring C to A would break transitivity. Continuity and independence are other usual conditions of the formal expected-utility theorem.

### Relation to Bayes {#relation-to-bayes}

Bayes updates the probabilities after evidence. Expected utility then uses those probabilities to compare actions. The most likely explanation is not always linked to the best action, because different mistakes can have different costs.

### Limits {#limits}

The result depends on suitable outcome probabilities and utility values. Missing outcomes or wrong preferences can change the choice. A single expected value can also hide important risk differences unless utilities and decision limits capture them.

**For 10 to 15 marks:** Define utility, separate it from probability, state the formula, solve the example, explain the theorem's main idea, and connect it to Bayes and decision limits.

## Answer 5 Image and face recognition {#answer-5-image-and-face-recognition}

**Asked:** May 2024 Q7b, one paper.

**Question:** Explain the need and uses of image and face recognition in AI.

### Meaning {#meaning-4}

Image recognition finds what is shown in a picture. It may assign a label such as car, flower, or damaged part.

Face detection finds where a face is. Face recognition tries to compare or identify a face using suitable examples. Detecting a face and identifying a person are different tasks.

### Why needed {#why-needed}

A picture contains many pixel values. A pixel is a small part of the image. The system must turn these values into useful patterns rather than compare every picture as identical raw data.

Pictures change with light, angle, size, background, and partial covering. A useful model should handle the changes relevant to its task.

### Common stages {#common-stages}

1. Collect suitable images and labels.
2. Prepare them in the required size and form.
3. Find an object or face region when needed.
4. Extract features or let a trained model learn them.
5. Predict a class or compare feature representations.
6. Check the result against the task's decision rule.

A feature is a useful property or learned numerical description. A label is the answer supplied for a training example.

### Example {#example-2}

A factory image system learns from pictures of good and damaged parts. For a new picture, it predicts a damage label. Workers can inspect flagged cases.

A face-verification system asks whether two suitable face images match. Face identification asks which stored person, if any, matches a query image. These need different evaluation settings.

### Uses {#uses}

Image recognition can help sort objects, inspect parts, search image collections, and study photographed material. Face-related systems may support identity checks or organised image search when the setting permits it.

### Limits {#limits-1}

Poor lighting, low-quality pictures, and new conditions can reduce accuracy. Performance can differ across groups and settings. A high score on one test set does not promise the same result everywhere.

An unclear case should not be presented as certain. Evaluation should check errors relevant to the actual task, rather than only the training examples.

**For 10 to 15 marks:** Define the terms, separate detection and recognition, explain the need and stages, give an example, and describe uses and limits.

## Answer 6 Fuzzy logic {#answer-6-fuzzy-logic}

**Asked:** December 2024 Q8(iv), one paper.

**Question:** Explain fuzzy logic with an example.

### Meaning {#meaning-5}

Ordinary two-valued logic treats a statement as true or false. Fuzzy logic allows a degree of membership in a set.

This is useful for vague words such as warm, tall, or fast. A temperature may partly fit the word warm and partly fit hot.

A membership value ranges from zero to one. Zero means not in that fuzzy set. One means full membership according to the chosen definition.

### Example {#example-3}

Suppose the defined “hot” set gives 28 degrees a membership of 0.7. This does not mean a 70 percent chance that the measured temperature is hot. The temperature is known. The number describes how strongly it fits the chosen vague label.

Probability deals with uncertainty about events. Fuzzy membership deals with degree of fit to a concept. They should not be treated as the same number.

### Basic operations {#basic-operations}

For one common choice of fuzzy operators:

```text
AND(a,b) = min(a,b)
OR(a,b)  = max(a,b)
NOT(a)   = 1-a
```

If warm=0.6 and humid=0.8, warm AND humid has value 0.6 using this rule. Other fuzzy systems can choose other suitable operators.

### Fuzzy controller stages {#fuzzy-controller-stages}

1. **Fuzzification:** turn exact inputs into membership values.
2. **Rule use:** apply rules such as IF room is hot THEN fan is fast.
3. **Combine outputs:** put together results from matching rules.
4. **Defuzzification:** turn the final fuzzy result into a usable number, such as fan speed.

A membership function defines the shape of a fuzzy set. A triangle or trapezoid is a common simple shape.

### Benefits and limits {#benefits-and-limits-2}

Fuzzy rules can express some human control ideas without a very exact physical model. Changes can be smooth rather than a single sharp on-off boundary.

But membership shapes and rules need careful choice. The system does not automatically learn the right meanings. A badly chosen rule base can still give poor results.

**For 10 to 15 marks:** Define fuzzy membership, compare with ordinary logic and probability, give operations and a calculation, explain the controller stages, and discuss uses and limits.
