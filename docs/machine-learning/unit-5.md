---
title: "Unit 5 SVM Bayesian Learning and Uses"
sidebar_label: "Unit 5: SVM Bayesian Learning and Uses"
---

This unit explains a margin-based model, learning with probabilities, and important ML uses. It also gives the ImageNet case study.

## Answer 1 Support vector machine and margin {#answer-1-support-vector-machine-and-margin}

**Study next:** Asked in November 2022 and November 2023.

**Question:** Explain the SVM model, its goal, margin calculation, and advantages.

### Meaning {#meaning}

A Support Vector Machine, or **SVM**, is a model often used for classification. A basic linear SVM chooses a separating boundary with a large margin.

A boundary separates predicted classes. In two dimensions it can be a line. In more dimensions it is called a **hyperplane**.

Support vectors are training examples that determine the fitted boundary through the SVM solution. In the simple hard-margin picture, they are the closest examples from the classes.

### Linear decision rule {#linear-decision-rule}

```text
decision score = w dot x + b
```

x is the input vector. w gives the boundary direction and scale. b shifts the boundary. A positive or negative score chooses one of the two classes in this basic setting.

The dot product means multiply matching vector entries and add them.

### Margin {#margin}

In the usual canonical hard-margin scaling, the two supporting planes are:

```text
w dot x + b = +1
w dot x + b = -1
```

The distance from the decision plane to either supporting plane is `1/||w||`. The full width between the supporting planes is `2/||w||`.

`||w||` means the vector length. For w=(3,4), the length is `sqrt(3^2+4^2)=5`. The one-side margin is 0.2 and the full width is 0.4.

State which margin convention you use. Some books use margin for the half-width and some for the full width.

### Simple one-dimensional example {#simple-one-dimensional-example}

Negative examples are -1 and 0. Positive examples are 2 and 3. A useful boundary is x=1. The closest points are zero and two.

Using w=1 and b=-1, those two support points have scores -1 and +1. Each is one unit from the boundary. The full margin width is two.

### Training objective {#training-objective}

The hard-margin model minimises `0.5*||w||^2` while requiring `y_i*(w dot x_i+b) >= 1`. The labels y_i are minus one or plus one.

Real classes may overlap. A **soft-margin** SVM allows violations and adds a penalty controlled by C. Larger C puts more cost on violations in this objective.

### Nonlinear boundaries {#nonlinear-boundaries}

A kernel gives an inner-product calculation in a feature space. It can support a nonlinear boundary without explicitly writing every mapped feature. Linear and RBF are common kernel choices.

### Good points and limits {#good-points-and-limits}

SVMs can work well on suitable small or medium data sets and many-feature tasks. Margin control provides a clear training principle.

But scaling, C, and kernel settings matter. Training can be costly on very large data. Probabilities are not automatically supplied by the raw decision score.

**For 10 to 15 marks:** Define the model and support vectors, give the decision rule, derive or explain margin width, solve a numeric example, and discuss soft margins, kernels, and limits.

Reference for the full-width convention: [MIT notes on SVM problems](https://web.mit.edu/dxh/www/svm.html).

## Answer 2 Bayesian learning importance and difficulties {#answer-2-bayesian-learning-importance-and-difficulties}

**Study next:** Asked in November 2023 and May 2024.

**Question:** Explain Bayesian learning with an example. Give its importance and difficulties.

### Meaning {#meaning-1}

Bayesian learning updates beliefs about possible models using data. It combines prior knowledge with how well each model explains the observed examples.

A hypothesis H is a possible model. D is the observed data.

```text
P(H|D) = P(D|H)*P(H) / P(D)
```

| Term | Easy meaning |
| --- | --- |
| Prior P(H) | Belief before these data |
| Likelihood P(D given H) | Chance of these data if H is the model |
| Posterior P(H given D) | Updated belief after seeing data |
| Evidence P(D) | Overall chance of the data under the model set |

The posterior is a probability distribution over the considered hypotheses. It is not just one fixed answer.

### Worked example {#worked-example}

There are two possible coin models. H1 gives a head with probability 0.5. H2 gives a head with probability 0.8. Initially give each model probability 0.5.

We see two heads in independent tosses under each model.

```text
P(HH|H1) = 0.5*0.5 = 0.25
P(HH|H2) = 0.8*0.8 = 0.64
P(HH) = 0.25*0.5 + 0.64*0.5 = 0.445
P(H2|HH) = 0.64*0.5 / 0.445 = 0.7191
P(H1|HH) = 0.2809
```

The data increase belief in H2. They do not prove it with certainty. More evidence can change the posterior again.

### Choosing or combining models {#choosing-or-combining-models}

A **MAP** choice takes the hypothesis with the largest posterior. A **maximum likelihood** choice uses only the likelihood, without the prior term in its selection score.

A Bayesian prediction can average predictions from several hypotheses, weighted by posterior probabilities. This can keep model uncertainty rather than pretending one model is certainly correct.

### Importance {#importance}

The method gives a clear rule for updating with evidence. Priors can express useful earlier knowledge. It can report uncertainty and combine new data with old information.

It can be useful when several explanations remain possible. It also gives a common language for learning and prediction.

### Difficulties {#difficulties}

Choosing a suitable prior can be hard. The true data process may not fit any chosen model. Exact posterior calculation can be expensive for large model spaces.

Some systems need approximate methods. Poor independence assumptions or wrong likelihoods can mislead the result. A very confident probability is only as useful as the assumptions and evidence behind it.

### Common mistake {#common-mistake}

`P(D|H)` and `P(H|D)` are different. The chance of data under a model is not automatically the chance that the model is correct after seeing the data.

**For 10 to 15 marks:** State the formula, explain all terms, solve the coin example, compare MAP and likelihood, and discuss importance and difficulties.

## Answer 3 ML uses in vision speech and language {#answer-3-ml-uses-in-vision-speech-and-language}

**Study first as a broad group:** ML uses or task benefits appear in all 3 papers. Speech is directly asked in November 2023.

**Question:** Explain important ML uses, especially speech processing.

### Meaning {#meaning-2}

ML uses learned patterns to make predictions or support decisions. The data and output depend on the application.

A **pipeline** is the ordered flow from raw input to a result. Each stage can affect the next one.

### Computer vision {#computer-vision}

Computer vision works with images or video. Classification gives a picture label. Detection finds object locations and types. Segmentation labels regions or pixels.

A factory example finds damaged parts. The pipeline collects images, prepares them, learns features, predicts labels, and checks errors on separate images.

Good performance on one camera setup may not carry over to different light or backgrounds.

### Speech processing {#speech-processing}

Speech processing works with recorded sound. Speech recognition turns speech into text. Speech synthesis makes speech from text. Speaker-related tasks study who is speaking, while language content asks what was said.

A basic recognition pipeline is:

```text
Sound → suitable sampling → short frames → features or learned encoder
      → sequence model and decoder → text
```

Sampling turns sound into a sequence of numeric measurements. Short frames describe brief time regions. Features such as a spectrogram show how energy changes across frequencies.

A model links sound patterns to text units. A decoder chooses an output sequence. RNN-based models are one approach; the task is not limited to one architecture.

Noise, accents, speed, overlapping speakers, and unfamiliar words can make recognition hard. Word error rate is one common measure. It counts substitutions, deletions, and insertions relative to reference words.

### Natural language processing {#natural-language-processing}

NLP works with human language. Uses include translation, classifying text, finding named entities, and answering questions.

Text must be turned into model inputs such as tokens and learned vectors. Context matters because a word can have several meanings.

BLEU is one translation measure, explained in Unit 4. It is not a universal measure for every NLP task.

### Other uses {#other-uses}

Recommendation systems suggest items. Regression predicts demand or price. Clustering groups cases. Anomaly detection flags unusual patterns.

### Benefits and limits {#benefits-and-limits}

ML can handle large amounts of data and support repeated decisions. But models may fail outside their training conditions. Labels and measurements can be wrong. Some errors matter more than others.

Choose measures that match the task. For example, an object detector needs location checks as well as class labels. Do not use one accuracy number as proof that every task works equally well.

**For 10 to 15 marks:** Explain the three fields with tasks and examples, give the full speech pipeline, describe benefits, and discuss data changes and task-specific error measures.

## Answer 4 ImageNet competition case study {#answer-4-imagenet-competition-case-study}

**Study next:** Asked in November 2023. It is named in Unit 5 of the syllabus.

**Question:** Explain ImageNet and its role in the growth of image learning.

### Meaning {#meaning-3}

ImageNet is a large image data resource organised by object categories. ILSVRC means **ImageNet Large Scale Visual Recognition Challenge**.

The challenge provided tasks, data splits, and evaluation rules so different methods could be compared more consistently.

The commonly studied 2012 classification task used 1,000 classes. Do not assume that every ImageNet version or challenge task has exactly the same data and rules.

### Main task ideas {#main-task-ideas}

Image classification predicts the object class in an image. Localisation also asks where an object is. Detection can involve locating and naming multiple objects.

A bounding box is a rectangle marking an object's position. These tasks need different output and scoring rules.

### Classification evaluation {#classification-evaluation}

**Top-one accuracy** checks whether the first predicted class is correct. **Top-five accuracy** checks whether the correct class appears among the first five predictions.

For example, if the correct class is the third choice, top-five counts a success but top-one does not. Error rate is the corresponding failure proportion.

### Historical lessons {#historical-lessons}

The AlexNet result in the 2012 challenge showed the strength of deep CNN training at that scale. Later systems studied deeper networks, different blocks, and improved training methods.

Inception is one important design example. It combines several branches and uses computation carefully. Unit 3 explains the block rather than asking you to memorise a recent leaderboard.

### Typical case-study workflow {#typical-case-study-workflow}

1. Prepare labelled images and suitable train-validation-test splits.
2. Resize or crop inputs with consistent rules.
3. Train a model and tune using validation results.
4. Apply the official evaluation method for the chosen task.
5. Analyse which classes and image conditions cause errors.

Use augmentation only where it keeps the intended label. Do not tune repeatedly on a hidden or final test set.

### Influence on transfer learning {#influence-on-transfer-learning}

Models trained on a large image task can provide useful features for another image task. This made pretrained CNNs valuable starting points for smaller data sets.

The target task still needs its own evaluation. Source-task success does not guarantee success everywhere.

### Limits {#limits}

Benchmark images cover only part of the real world. A model can learn background clues or other unwanted shortcuts. Category balance, labels, and changed input conditions matter.

A challenge score is a useful comparison under its rules. It is not a complete measure of every kind of visual understanding.

**For 10 to 15 marks:** Define ImageNet and ILSVRC, explain tasks and top-one/top-five, give historical lessons and workflow, and discuss transfer learning and benchmark limits.

Reference: [the ImageNet challenge research paper](https://arxiv.org/abs/1409.0575).
