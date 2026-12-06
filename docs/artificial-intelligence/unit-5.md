---
title: "Unit 5 Probability Expert Systems and Learning"
sidebar_label: "Unit 5: Probability Expert Systems and Learning"
---

This unit explains uncertain information, rule-based expert systems, and learning. Start with Bayes and expert systems. Read the certainty-factor answer after the directly asked topics.

The counts are in [01 Important Topics and Repeated Questions](./important-topics.md). Extra questions such as fuzzy logic and ANN are in [05 Extra Old Paper Questions](./extra-questions.md).

## Answer 1 Probability conditional probability and Bayes rule {#answer-1-probability-conditional-probability-and-bayes-rule}

**Study first:** General probability appears in 2 papers. Bayes appears in 3 papers.

**Question:** Why do we need probability in AI? Explain conditional probability and Bayes theorem with an example.

### Meaning {#meaning}

Sometimes facts are missing or measurements are noisy. We may not know one certain answer. **Probability** is a number used to describe how likely an event is.

It ranges from zero to one. Zero means impossible in the model. One means certain in the model. A probability of 0.7 means 70 percent.

An event is a possible result, such as rain tomorrow. Probability helps AI compare possible explanations and update beliefs with evidence.

### Basic rules {#basic-rules}

```text
0 <= P(A) <= 1
P(not A) = 1 - P(A)
P(A and B) = P(A given B) * P(B)
```

Conditional probability means the chance of A when we know B happened:

```text
P(A|B) = P(A and B) / P(B), when P(B) > 0
```

The vertical line means “given”. A and B are independent when knowing B does not change the chance of A. Then `P(A and B)=P(A)*P(B)`.

### Bayes rule {#bayes-rule}

```text
P(H|E) = P(E|H) * P(H) / P(E)
```

H is a possible explanation. E is the evidence.

| Term | Easy meaning |
| --- | --- |
| Prior, P(H) | Chance before this evidence |
| Likelihood, P(E given H) | How likely the evidence is if H is true |
| Evidence probability, P(E) | Overall chance of this evidence |
| Posterior, P(H given E) | Updated chance after the evidence |

### Worked example {#worked-example}

Suppose 10 percent of a factory's items are faulty. A warning appears on 80 percent of faulty items. It also appears on 20 percent of good items.

What is the chance an item is faulty when a warning appears?

```text
P(Faulty) = 0.1
P(Good) = 0.9
P(Warning|Faulty) = 0.8
P(Warning|Good) = 0.2

P(Warning) = 0.8*0.1 + 0.2*0.9 = 0.26
P(Faulty|Warning) = 0.8*0.1 / 0.26
                  = 0.3077, or about 30.77 percent
```

The warning does not mean the item is certainly faulty. Many items are good, so false warnings also matter.

### Why useful {#why-useful}

Bayes helps update a belief instead of ignoring earlier information. It is used in classification, fault finding, and uncertain reasoning.

A **Bayes classifier** chooses a class using posterior probabilities. For an email example, it compares the chance of spam with the chance of non-spam given the words.

Naive Bayes uses an extra assumption: features are conditionally independent given the class. This can simplify the calculation, but the assumption may only be an approximation.

### Limits {#limits}

The result depends on the input probabilities and model. Wrong rates can give wrong answers. `P(H|E)` and `P(E|H)` are different; do not swap them. Make sure the evidence probability includes all relevant alternatives.

**For 10 to 15 marks:** Define probability and uncertainty, give rules, explain conditional probability, state Bayes, define its terms, solve the example, and describe uses and limits.

## Answer 2 Bayesian networks {#answer-2-bayesian-networks}

**Study next:** Directly asked in December 2024. Bayes itself appears in 3 papers.

**Question:** Explain a Bayesian network with a diagram and example.

### Meaning {#meaning-1}

A Bayesian network shows uncertain links between variables. It combines a directed graph with probability tables.

A **variable** is something that can take different values. For example, Rain can be true or false. An arrow shows which variables directly affect the probability table for another variable in the model.

The graph has no directed cycle. This means we cannot follow arrows and return to the same node.

### Main parts {#main-parts}

1. Nodes for variables.
2. Directed arrows for parent-child links.
3. A probability table for each node given its parents.
4. The no-cycle rule.

A table for a node without parents gives its prior probabilities. A table for a child gives conditional probabilities. This is often called a **CPT**.

### Small example {#small-example}

```text
Rain ──> WetRoad
```

Suppose:

```text
P(Rain) = 0.2
P(WetRoad|Rain) = 0.9
P(WetRoad|NoRain) = 0.1
```

The chance of a wet road is:

```text
0.9*0.2 + 0.1*0.8 = 0.26
```

If we see a wet road, Bayes gives:

```text
P(Rain|WetRoad) = 0.9*0.2 / 0.26
               = 0.6923, or about 69.23 percent
```

A wet road raises the chance of rain. It does not make rain certain because the road can be wet for another reason.

### Larger structure {#larger-structure}

```text
        Cloudy
        /    \
      Rain  Sprinkler
        \    /
        WetGrass
```

The full joint probability can be written:

```text
P(C,R,S,W) = P(C) * P(R|C) * P(S|C) * P(W|R,S)
```

This network assumes Rain and Sprinkler are independent when Cloudy is known. The graph's missing links carry assumptions too. Independent means knowing one does not add information about the other under that condition.

The model can reason from causes to observations or from observations back to possible causes. The arrow direction does not limit the direction of every probability question.

### Benefits and limits {#benefits-and-limits}

Networks organise probability knowledge and show useful conditional links. They can combine prior knowledge with new evidence.

But choosing a correct graph and useful tables can be difficult. In large networks, exact calculation can take much work. An arrow is not automatically proof of a real cause; a causal reading needs further assumptions.

**For 10 to 15 marks:** Define the network, explain its parts, draw both examples if useful, solve the small probability question, explain table factorisation, and give benefits and limits.

Reference for graph and table rules: [Berkeley AI notes on Bayes nets](https://inst.eecs.berkeley.edu/~cs188/textbook/bayes-nets/structure.html).

## Answer 3 Expert system structure features and uses {#answer-3-expert-system-structure-features-and-uses}

**Study first:** Asked in 4 of 5 papers. November 2022 gives a full 14 mark question.

**Question:** Define an expert system. Draw and explain its main parts, features, and uses.

### Meaning {#meaning-2}

An **expert system** gives advice in a narrow field using stored knowledge and reasoning rules.

Its **knowledge base** holds facts and rules gathered from skilled people. Its **inference engine** applies those rules to the current facts to reach a conclusion.

A computer fault adviser may use a user's answers to suggest checks. Its advice is limited by its rules and the facts supplied. It does not have all the knowledge or judgement of a person.

Source: [eStudyHindi: Expert systems](https://estudyhindi.com/2022/07/30/expert-system-hindi/).

### Main diagram {#main-diagram}

```text
Human expert → Knowledge collection → Knowledge base
                                      ↕
User ↔ User interface ↔ Inference engine ↔ Working memory
                              ↕
                      Explanation part
```

### Parts {#parts}

- **Knowledge base:** general facts and rules about the field.
- **Inference engine:** uses facts and rules to reach conclusions.
- **User interface:** lets users enter details and read advice.
- **Working memory:** facts for the current case.
- **Explanation part:** shows the rule path behind an answer.
- **Knowledge collection tools:** help people add and correct knowledge.

These parts work together. A large rule base alone cannot guarantee a correct answer; the rules and current facts must be suitable.

Source: [eStudyHindi: Expert systems](https://estudyhindi.com/2022/07/30/expert-system-hindi/).

### Working example {#working-example}

Consider a simple printer helper, using teaching rules rather than a complete repair system:

```text
IF printer has no power, THEN check power connection.
IF power is on AND paper is absent, THEN add paper.
```

The user says power is on and paper is absent. These facts go into working memory. The engine matches the second rule and suggests adding paper. The explanation can name the facts and rule used.

### Features {#features}

An expert system has a limited subject area. Its stored knowledge is separate from the reasoning procedure in many designs. It gives repeatable rule-based answers and may explain them.

Some systems can handle uncertain evidence. The exact method depends on the system; not every expert system uses certainty factors.

### Uses {#uses}

Common uses include machine fault finding, configuration, technical support, and interpreting specialist observations. A configuration system helps choose parts that work together.

### Benefits and limits {#benefits-and-limits-1}

The system can make useful knowledge available repeatedly. Rules can sometimes be checked and updated without rewriting the whole engine.

But collecting good knowledge is difficult. New or unusual cases may fall outside the rules. Wrong inputs can cause wrong advice. The system needs regular review when its field changes.

**For 10 to 15 marks:** Give the meaning, draw the labelled diagram, explain every part, show the rule cycle, and give features, uses, benefits, and limits.

## Answer 4 Expert knowledge collection and MYCIN {#answer-4-expert-knowledge-collection-and-mycin}

**Study next:** Knowledge for expert systems and MYCIN were directly asked in November 2022.

**Question:** What knowledge is needed for an expert system? Explain knowledge acquisition and MYCIN.

### Kinds of knowledge {#kinds-of-knowledge}

An expert system needs more than a list of final answers.

| Kind | Easy meaning | Teaching example |
| --- | --- | --- |
| Facts | What is known about the field | A printer needs paper |
| Rules | What follows when conditions hold | No paper leads to a paper warning |
| Procedures | How to do a task | Steps for checking a setting |
| Heuristics | Useful experience-based guidance | Check common faults before rare ones |
| Structural knowledge | How parts and ideas are related | A printer is connected to a computer |
| Meta-knowledge | Knowledge about using other knowledge | Which rule group to try first |

The system may also need limits, exceptions, and measures of confidence. Current-case facts must be kept separate from general field knowledge.

### Knowledge acquisition {#knowledge-acquisition}

Knowledge acquisition means collecting and organising knowledge for the system.

1. Choose the subject area and goal.
2. Talk to experts and study reliable records.
3. Write down facts, rules, and exceptions.
4. Put them into the chosen representation.
5. Test on sample and difficult cases.
6. Ask experts to review results.
7. Correct and maintain the knowledge.

A person who turns expert knowledge into system rules is often called a **knowledge engineer**.

Experts may use experience that is hard to explain. They may also disagree. This makes collection slow. It is often called the knowledge acquisition bottleneck: the knowledge stage limits progress.

### MYCIN {#mycin}

MYCIN was an early research expert system at Stanford. It used rules to help reason about certain bacterial infections and treatment choices. It is studied as a historical example of rule-based reasoning.

It used backward chaining to work towards a conclusion. It also used certainty factors for uncertain evidence. It could explain parts of its reasoning and ask the user for needed facts.

Historical reference: [NIST overview of expert systems](https://nvlpubs.nist.gov/nistpubs/Legacy/IR/nbsir82-2505.pdf).

### Advantages shown by MYCIN {#advantages-shown-by-mycin}

It showed how specialist rules could be kept separate from much of the inference process. It gave a clear example of goal-based reasoning. Its explanation ability helped users inspect the rule path. Its uncertainty method went beyond plain true-or-false rules.

### Limits and lessons {#limits-and-lessons}

Research performance on selected cases does not mean a system is ready for every real case. Knowledge entry, data quality, unusual situations, and use in everyday work matter too.

An expert-system **shell** supplies reasoning tools without a complete subject knowledge base. New field rules are added to build a system. Shells and Vidwan are in the syllabus, but they have no direct question in these papers.

**For 10 to 15 marks:** Explain knowledge types and collection steps, describe the expert and engineer roles, then give MYCIN's purpose, working, advantages, and lessons as requested.

## Answer 5 Learning methods and learning by induction {#answer-5-learning-methods-and-learning-by-induction}

**Study next:** General learning or induction appears in May 2024 and June 2025.

**Question:** Explain learning in AI. Compare rote, induction, and explanation-based learning.

### Meaning {#meaning-3}

**Learning** uses experience to improve a model, rule, or choice. Experience may be examples or feedback.

Stored knowledge tells us what is known. Reasoning uses it. Learning changes what the system can use later. People still choose the task and check results.

Source: [eStudyHindi: Machine learning and its types](https://estudyhindi.com/2026/04/23/machine-learning-kya-hai-hindi/).

### Rote learning {#rote-learning}

Rote learning stores a result so it can be used again. For example, a program saves a solved puzzle state and its next move.

It avoids solving exactly the same task again. But simply storing an answer does not give a general rule for every new case. Memory use can grow as more results are saved.

### Learning by induction {#learning-by-induction}

Induction finds a general pattern from particular examples.

Suppose we have labelled fruit examples with colour, shape, and fruit name. A learner tries to find rules that predict the name for a new example.

Steps:

1. Collect examples and useful features.
2. Separate training examples from test examples.
3. Search for a pattern or rule.
4. Check predictions on data not used to fit it.
5. Change the rule if needed.

A feature is an input detail, such as colour. A label is the wanted answer, such as fruit type.

One example does not prove a universal rule. Poor or one-sided examples can lead to wrong generalisation. **Overfitting** means fitting the training cases too closely and doing poorly on new cases.

### Explanation-based learning {#explanation-based-learning}

Explanation-based learning, or **EBL**, studies why an example works using existing domain rules. It then saves a useful general form of that explanation.

For example, a planner studies why one block-moving plan succeeds. It identifies the needed conditions rather than remembering only the block names. It can then apply the plan pattern to other blocks that meet those conditions.

EBL depends strongly on correct prior knowledge. It often makes existing reasoning faster; it is not the same as finding a statistical rule from many unrelated examples.

### Comparison {#comparison}

| Method | Main idea | Main limit |
| --- | --- | --- |
| Rote | Store a result | Little generalisation by itself |
| Induction | Learn a pattern from examples | Pattern may be wrong on new data |
| EBL | Explain an example using known rules | Needs useful prior rules |

### Another learning grouping {#another-learning-grouping}

**Supervised learning** uses input examples with wanted answers. **Unsupervised learning** looks for structure without those answer labels. **Reinforcement learning** improves action choice using rewards from interaction.

These are another way to group learning tasks. They do not simply replace the three classical syllabus names above.

**For 10 to 15 marks:** Define learning, separate knowledge and reasoning, explain all three syllabus methods with examples, compare them, and discuss generalisation and limits.

## Extra syllabus answer Certainty factors and uncertain knowledge {#extra-syllabus-answer-certainty-factors-and-uncertain-knowledge}

**Read after the asked topics:** Certainty factor is named in Unit 5, but no direct question was found in these five papers.

**Question:** What is a certainty factor? How is it different from probability?

### Meaning {#meaning-4}

A certainty factor, or **CF**, is a score used by some rule systems to express support for or against a conclusion.

In the classic MYCIN-style idea, the score ranges from minus one to plus one. A positive value supports the conclusion. A negative value supports its opposite. Zero gives no net support.

A CF is not automatically a probability. For example, CF 0.7 should not simply be read as a 70 percent statistical chance.

### Belief and disbelief {#belief-and-disbelief}

A common teaching formula is:

```text
CF(H,E) = MB(H,E) - MD(H,E)
```

MB means measure of belief. MD means measure of disbelief. H is the conclusion and E is the evidence.

The score depends on how the system defines and uses these measures. It is not a replacement for every law of probability.

### Combining positive support {#combining-positive-support}

For two positive supporting CF values, a common combination is:

```text
CFcombined = CF1 + CF2 * (1 - CF1)
```

If the values are 0.6 and 0.5, the combined score is `0.6 + 0.5*0.4 = 0.8`.

This formula is for that same-sign support case. Conflicting or negative evidence needs the matching rule for that case. Do not apply the positive formula to every pair of numbers.

### Example use {#example-use}

A machine-fault system may have several uncertain rules pointing to the same fault. It uses its chosen CF rules to combine support and rank possible conclusions.

It should still show which evidence was used. Two rules based on the same underlying fact should not blindly be treated as completely separate support.

### Benefits and limits {#benefits-and-limits-2}

CFs can make uncertainty handling practical in a rule system. They are often easier for experts to state than a complete joint probability model.

But the numbers can be subjective. Different combination rules can give different results. Probability theory has a different formal meaning and should not be mixed with CFs without explanation.

**For 10 to 15 marks:** Define CF and its range, explain MB and MD, work the positive-support example, describe a use, and compare with probability.

Reference for the original CF model and its relation to probability: [MYCIN research chapter on certainty factors](https://people.dbmi.columbia.edu/~ehs7001/Buchanan-Shortliffe-1984/Chapter-12.pdf).
