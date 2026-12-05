---
title: "ML important topics and repeated questions"
sidebar_label: "Important topics and counts"
---

The counts use **three different papers**: November 2022, November 2023, and May 2024. No duplicate was found. The full list has **54 question parts and short-note choices**.

## How to read the counts {#how-to-read-the-counts}

- **Papers out of 3** counts different papers containing the topic.
- **Times asked** counts question parts and short-note choices.
- A question can belong to more than one topic. Do not add overlapping topic counts.
- Similar questions are grouped by meaning. This does not mean their exact words were the same.
- **Very important** means asked in all 3 papers. **Important** means asked in 2. **Prepare next** means asked in 1.
- With only three papers, a one-time topic can still matter. Use the syllabus and cover every unit.
- Optional short notes are counted because they are still exam choices.

## Original papers {#original-papers}

| Code | Exam | File |
| --- | --- | --- |
| N22 | November 2022 | [mca-304-1-machine-learning-nov-2022.pdf](/downloads/machine-learning/Sources/mca-304-1-machine-learning-nov-2022.pdf) |
| N23 | November 2023 | [mca-304-1-machine-learning-nov-2023.pdf](/downloads/machine-learning/Sources/mca-304-1-machine-learning-nov-2023.pdf) |
| M24 | May 2024 | [mca-304-1-machine-learning-may-2024.pdf](/downloads/machine-learning/Sources/mca-304-1-machine-learning-may-2024.pdf) |

The papers show 70 marks, three hours, and any five questions out of eight. A complete question has 14 marks. Many parts have 6 to 8 marks. The notes give fuller material for 10 to 15 mark preparation. Answer only what is asked.

## Unit 1 {#unit-1}

Read [Unit 1 ML Basics and Data](./unit-1.md).

| Topic | Papers out of 3 | Times asked | Study order | Paper and question |
| --- | --- | --- | --- | --- |
| ML meaning scope benefits and issues | 3 | 4 | Very important | N22 Q1a; N23 Q1a; M24 Q1a; M24 Q7b |
| Supervised and unsupervised learning | 2 | 2 | Important | N22 Q1b; N23 Q6a |
| ML model types | 1 | 1 | Prepare next | N22 Q2a |
| Hypothesis space and inductive bias | 1 | 1 | Prepare next | N23 Q1b |
| Data normalization | 2 | 2 | Important | N22 Q8a; M24 Q6b |
| Training and testing data | 1 | 1 | Prepare next | M24 Q2a |
| Data visualization | 2 | 2 | Important | N23 Q7b; M24 Q1b |
| K means clustering | 2 | 2 | Important | N23 Q3a; M24 Q3a |
| Regression and classification | 1 | 1 | Prepare next | M24 Q7a |

## Unit 2 {#unit-2}

Read [Unit 2 Neural Networks and Training](./unit-2.md).

| Topic | Papers out of 3 | Times asked | Study order | Paper and question |
| --- | --- | --- | --- | --- |
| Activation functions including sigmoid | 2 | 2 | Important | N22 Q2b; M24 Q8a |
| Gradient descent | 2 | 2 | Important | N22 Q3a; N23 Q2b |
| Backpropagation | 2 | 2 | Important | N22 Q8b; N23 Q2a |
| Autoencoders | 2 | 2 | Important | N22 Q3b; N23 Q8d |
| Weight initialization | 1 | 1 | Prepare next | M24 Q2b |
| Batch normalization | 1 | 1 | Prepare next | M24 Q6b |
| Dropout | 1 | 1 | Prepare next | M24 Q8b |

## Unit 3 {#unit-3}

Read [Unit 3 CNN and Transfer Learning](./unit-3.md).

| Topic | Papers out of 3 | Times asked | Study order | Paper and question |
| --- | --- | --- | --- | --- |
| CNN implementation with TensorFlow or Keras | 2 | 2 | Important | N22 Q5a; N23 Q6b |
| CNN meaning and layers | 2 | 2 | Important | N23 Q4b; M24 Q5a |
| Stride subsampling and pooling | 2 | 3 | Important | N22 Q8c; N23 Q3b; N23 Q8a |
| Inception network | 1 | 1 | Prepare next | M24 Q3b |
| Transfer learning | 1 | 1 | Prepare next | N22 Q4b |
| One shot learning | 1 | 1 | Prepare next | N22 Q4b |
| Dimension reduction | 1 | 1 | Prepare next | M24 Q5b |

## Unit 4 {#unit-4}

Read [Unit 4 RNN and Reinforcement Learning](./unit-4.md).

| Topic | Papers out of 3 | Times asked | Study order | Paper and question |
| --- | --- | --- | --- | --- |
| RNN working and types | 1 | 1 | Prepare next | N22 Q6a |
| BLEU score | 1 | 1 | Prepare next | N22 Q8d |
| Reinforcement learning framework | 2 | 2 | Important | N23 Q4a; M24 Q8d |
| Markov decision process | 1 | 1 | Prepare next | M24 Q6a |
| Bellman equations | 2 | 2 | Important | N22 Q4a; N23 Q8b |
| Q learning | 2 | 2 | Important | N22 Q6b; M24 Q4a |
| SARSA | 1 | 1 | Prepare next | N22 Q5b |
| Value iteration and policy iteration | 1 | 1 | Prepare next | M24 Q8c |

## Unit 5 {#unit-5}

Read [Unit 5 SVM Bayesian Learning and Uses](./unit-5.md).

| Topic | Papers out of 3 | Times asked | Study order | Paper and question |
| --- | --- | --- | --- | --- |
| SVM and margin | 2 | 2 | Important | N22 Q7a; N23 Q5a |
| Bayesian learning | 2 | 2 | Important | N23 Q5b; M24 Q4b |
| ML tasks uses and benefits | 3 | 3 | Very important | N22 Q7b; N23 Q7a; M24 Q7b |
| Speech processing | 1 | 1 | Prepare next | N23 Q7a |
| ImageNet competition | 1 | 1 | Prepare next | N23 Q8c |

## Read related CNN questions together {#read-related-cnn-questions-together}

CNN layers appear in N23 and M24. CNN implementation appears in N22 and N23. Together, these CNN groups cover all three papers. Their separate counts above are not added because N23 contains both. Stride and pooling have their own count too.

## Important details about K means {#important-details-about-k-means}

N23 Q3a does not give starting centres. The worked answer uses the first three values: 5, 11, and 19. It states the rule for a distance tie. Other starting choices can give different valid groups.

The separators in the M24 scan are unclear. The worked answer reads the data as nine whole numbers: 2, 4, 10, 12, 3, 20, 30, 11, 25. It uses the stated starting centres 2 and 4. This reading is an assumption, not a claim that the blurry punctuation is certain.

## Unit placement and syllabus details {#unit-placement-and-syllabus-details}

Training and testing data are explained in Unit 1 as part of the workflow. Their effect on network training is used in Unit 2. K means is placed with unsupervised learning in Unit 1. Dimension reduction is placed in Unit 3 because the syllabus names it there.

The syllabus says “dance layer”. The notes use **dense layer**, the standard CNN term, and mark this reading in the unit map.

Some syllabus topics have no direct question in these papers. LSTM, GRU, attention, L1/L2, and actor-critic are explained as supporting parts of related answers. They are not given invented repeat counts.

## Check a count {#check-a-count}

Open [Question Register](./question-register.md) or `Question Register.csv`. Match the paper code and question number to the linked PDF. Old-paper counts guide study order; they do not promise the next exam questions.
