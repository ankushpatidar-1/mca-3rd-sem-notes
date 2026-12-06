---
title: "Unit 2 Neural Networks and Training"
sidebar_label: "Unit 2: Neural Networks and Training"
---

A neural network learns by changing weights to reduce error. This unit explains its main parts and training methods. Technical words are explained as they appear.

## Answer 1 Layers weights bias and activation functions {#answer-1-layers-weights-bias-and-activation-functions}

**Study next:** Activation functions appear in 2 papers. May 2024 directly asks about sigmoid.

**Question:** Explain a neural network and any three activation functions.

### Basic neuron {#basic-neuron}

A neuron is a calculation unit. It takes inputs, multiplies them by weights, adds a bias, and applies an activation function.

```text
z = w1*x1 + w2*x2 + b
output = activation(z)
```

A weight controls an input's influence. A bias is an added value that shifts the calculation. An activation function changes the sum into the unit's output.

For inputs 1 and 2, weights 0.5 and 0.25, and bias zero, z is one.

### Layers {#layers}

The input layer receives features. Hidden layers calculate intermediate features. The output layer gives the prediction.

```text
Inputs → hidden layer → another hidden layer → output
```

Suitable activation functions help hidden layers learn **nonlinear** patterns: patterns a simple straight-line rule cannot express. A network with only linear operations still behaves like a single linear map. More layers alone do not guarantee a better answer.

Source: [eStudyHindi: Neural networks: nonlinear relationships](https://estudyhindi.com/2019/02/23/advantage-neural-networks-hindi/).

### Sigmoid {#sigmoid}

```text
sigmoid(z) = 1 / (1 + exp(-z))
```

`exp` is the exponential function. Sigmoid gives values between zero and one. At zero, its value is 0.5. It is often used as an output for a binary-class probability model.

Its derivative is `s*(1-s)`, where s is the sigmoid output. Far from zero, the curve becomes flat and this derivative becomes small. That can slow learning through many layers.

### Tanh {#tanh}

```text
tanh(z) = (exp(z)-exp(-z)) / (exp(z)+exp(-z))
```

Tanh gives values between minus one and one. At zero, it gives zero. It is centred around zero, which can be useful in hidden calculations.

Its derivative is `1-tanh(z)^2`. It also becomes flat for very large positive or negative inputs.

### ReLU {#relu}

```text
ReLU(z) = max(0,z)
```

ReLU gives zero for a negative input and keeps a positive input. For -2 it gives zero; for 3 it gives three.

It is simple and widely used in hidden layers. The derivative is one for positive inputs and zero for negative inputs. At zero the mathematical derivative is undefined; software uses a chosen convention.

A unit that stays in the negative region may stop receiving useful gradient. This is sometimes called a dead ReLU.

### Comparison {#comparison}

| Function | Output range | Main point | Common limit |
| --- | --- | --- | --- |
| Sigmoid | 0 to 1, not including endpoints for finite input | Useful binary output | Small gradients at extremes |
| Tanh | -1 to 1, not including endpoints | Zero-centred | Small gradients at extremes |
| ReLU | 0 and above | Simple positive-side gradient | Can stay inactive |

Choose the output activation with the task and loss. A numeric regression output may use no nonlinear activation. A multi-class output may use softmax to turn scores into class probabilities.

**For 10 to 15 marks:** Explain the neuron and layers, give each formula and sample values, compare the three functions, and discuss linear and nonlinear models.

## Answer 2 Loss gradient descent and backpropagation {#answer-2-loss-gradient-descent-and-backpropagation}

**Study next:** Gradient descent and backpropagation each appear in 2 papers.

**Question:** Explain why gradient descent is used and give the backpropagation algorithm.

### Loss and gradient {#loss-and-gradient}

A **loss function** measures prediction error. Training tries to reduce it. Mean squared error is useful for many regression tasks. Cross-entropy is commonly used for classification.

A **gradient** tells how the loss changes when model values change. For one value w, it is the derivative of loss with respect to w. A derivative measures local rate of change.

### Gradient descent {#gradient-descent}

```text
new weight = old weight - learning rate * gradient
```

The learning rate controls step size. We move against the gradient to reduce the loss locally. A very large step can overshoot. A very small step can make training slow.

Steps: initialise parameters, predict, calculate loss, calculate gradients, update parameters, and repeat.

### Small example {#small-example}

Let `J(w)=(w-3)^2`. Its derivative is `2*(w-3)`. Start w=0 and use learning rate 0.1.

| Step | Current w | Gradient | New w | New loss |
| --- | --- | --- | --- | --- |
| 1 | 0 | -6 | 0.6 | 5.76 |
| 2 | 0.6 | -4.8 | 1.08 | 3.6864 |

The value moves towards three, where this loss is smallest.

### Batch choices {#batch-choices}

Batch gradient descent uses all training examples per update. Stochastic gradient descent uses one example per update. Mini-batch training uses a small group. Mini-batches balance computation and update frequency.

An epoch is one pass through the training data. A batch is one group used in an update.

### Backpropagation {#backpropagation}

Backpropagation calculates gradients through the network using the chain rule. The chain rule connects the effect of one calculation to the next.

1. Run a forward pass and save needed layer values.
2. Calculate the output loss.
3. Find how the output affects that loss.
4. Pass error derivatives backwards through each layer.
5. Calculate gradients for every weight and bias.
6. Use an update rule such as gradient descent.
7. Repeat for more batches and epochs.

Backpropagation finds gradients. Gradient descent uses them to update values. They are related but do different jobs.

### One-unit worked gradient {#one-unit-worked-gradient}

Let `prediction=w*x+b` and loss be `0.5*(prediction-y)^2`. Use x=2, y=5, w=1, and b=0.

Prediction is two and error is minus three. Loss is 4.5. The gradients are:

```text
weight gradient = error*x = -6
bias gradient = error = -3
```

At learning rate 0.1, w becomes 1.6 and b becomes 0.3. The new prediction is 3.5. The loss falls to 1.125.

### Training difficulties {#training-difficulties}

Very small gradients can slow learning. Very large gradients can make updates unstable. Suitable activations, initialisation, normalisation, and gradient clipping can help in different cases.

Momentum uses some earlier update direction to smooth changes. Hyperparameters, such as learning rate and layer size, are chosen using validation data. Nonlinear network training does not generally guarantee the best possible minimum.

**For 10 to 15 marks:** Define loss and gradient, state the update, solve a numeric step, give backpropagation steps, compare batch types, and explain training difficulties.

## Answer 3 Autoencoders and their uses {#answer-3-autoencoders-and-their-uses}

**Study next:** Asked in November 2022 and November 2023.

**Question:** What type of learning does an autoencoder use? Explain its structure and applications.

### Meaning {#meaning}

An autoencoder is a neural network trained to rebuild its input. Its wanted output comes from the input itself, rather than a separate human class label.

It is often described as unsupervised learning. More specifically, its input supplies its own target, which is a self-supervised setup.

### Structure {#structure}

```text
Input x → encoder → code z → decoder → reconstructed input x-hat
```

The **encoder** turns the input into a representation. The representation is called a code or latent vector. The **decoder** tries to rebuild the input from that code.

A common design has a small middle layer, called a bottleneck. It forces the model to keep useful information. Not every autoencoder has a smaller middle layer; other restrictions can also prevent simple copying.

### Learning steps {#learning-steps}

1. Give an input example.
2. Calculate its code with the encoder.
3. Rebuild it with the decoder.
4. Compare the reconstruction with the wanted original.
5. Use backpropagation to reduce reconstruction loss.
6. Repeat over training examples.

The loss may use squared error for suitable numeric data. Its form must fit the input type and chosen output model.

### Example {#example}

Suppose each input has ten values. An encoder maps them to three values. The decoder maps those three back to ten.

If the data have useful shared structure, the three-value code may preserve much of it. It cannot preserve every possible ten-number input perfectly without further assumptions.

### Types {#types}

A basic undercomplete autoencoder uses a smaller code. A denoising autoencoder receives a damaged input but tries to recover the clean original. A sparse autoencoder encourages only a few hidden units to be active.

These restrictions aim to learn a useful representation rather than memorise an identity function.

### Uses {#uses}

Autoencoders can support feature learning, dimension reduction, denoising, and some anomaly-detection tasks.

For anomaly detection, a model may learn normal examples. A new example with a large reconstruction error may be flagged. But this is not a perfect rule: unusual examples can sometimes reconstruct well, and normal examples can reconstruct poorly.

### Good points and limits {#good-points-and-limits}

They can learn without separate class labels and can capture nonlinear patterns. But reconstruction quality does not automatically mean the code is best for another task.

The model can overfit. An unrestricted network may learn to copy too easily. Training data, code size, loss, and model restrictions all matter.

**For 10 to 15 marks:** Define the learning setup, draw the encoder-code-decoder diagram, explain training and loss, give the example and types, and discuss uses and limits.

## Answer 4 Weight initialization {#answer-4-weight-initialization}

**Study next:** Directly asked in May 2024 Q2b.

**Question:** How are neural-network weights initialised? Why does the starting choice matter?

### Meaning {#meaning-1}

Weight initialisation gives starting values before training. Training then changes them using gradients.

The starting values affect signal size, gradient size, and how easily units learn different features. A poor start can make learning very slow or unstable.

### Why not all zeros {#why-not-all-zeros}

If hidden units start with identical weights and play the same role, they can receive identical updates. They then keep learning the same feature.

This is a symmetry problem. Small random differences help similar units learn different useful work.

Biases can often start at zero. The problem is not that every zero anywhere is forbidden. The issue is identical trainable hidden units that remain symmetric.

### Very small or very large values {#very-small-or-very-large-values}

Tiny weights can shrink signals through layers. Very large weights can create large values or push sigmoid and tanh into flat regions.

So “choose any random number” is not enough. The scale should fit the layer size and activation.

### Xavier or Glorot initialisation {#xavier-or-glorot-initialisation}

For a common normal version:

```text
weight variance = 2 / (fan_in + fan_out)
```

`fan_in` is the number of inputs to a unit. `fan_out` is the number of outgoing connections in the layer's usual calculation.

This method is often suitable for tanh-style networks. A uniform version uses a related range rather than the same normal distribution.

### He initialisation {#he-initialisation}

For a common normal version:

```text
weight variance = 2 / fan_in
```

It is designed for ReLU-like units. The standard deviation is the square root of the variance.

For fan_in=100, the variance is 0.02 and the standard deviation is about 0.1414. This is a distribution scale, not a rule that every weight equals 0.1414.

### Practical steps {#practical-steps}

Choose the layer and activation. Select a matching initialiser. Draw independent starting weights from its distribution. Set suitable biases. Train and monitor loss and gradient behaviour.

A fixed random seed can help repeat an experiment. It does not by itself ensure the result is good.

### Limits {#limits}

Good initialisation helps but does not replace good data, a suitable learning rate, or a useful architecture. Very deep and recurrent networks may need further methods for stable learning.

**For 10 to 15 marks:** Explain the purpose, zero-weight issue, scale problem, Xavier and He formulas, fan terms, numerical scale example, and training checks.

## Answer 5 Batch normalization dropout and regularization {#answer-5-batch-normalization-dropout-and-regularization}

**Study next:** Batch normalization and dropout are directly asked in May 2024. L1 and L2 are supporting syllabus topics.

**Question:** Explain batch normalization with an example. Explain dropout and regularisation.

### Batch normalization {#batch-normalization}

Batch normalization adjusts intermediate network values using statistics of a training mini-batch. It is different from scaling the raw data once before training.

For one feature or channel:

```text
normalised value = (x - batch mean) / sqrt(batch variance + epsilon)
output = gamma * normalised value + beta
```

Epsilon is a small number for numerical stability. Gamma and beta are learned scale and shift values.

For batch values two and four, the mean is three and variance is one. Ignoring the tiny epsilon for hand calculation, normalised values are minus one and one. If gamma=2 and beta=0.5, outputs are -1.5 and 2.5.

### Training and prediction {#training-and-prediction}

During ordinary training, batch statistics are used and moving statistics are updated. During ordinary prediction, saved moving statistics are used. The layer does not normally calculate a new test-batch mean for every prediction.

Batch normalization can help training, but results depend on the model and data. Tiny batches and changing data can cause difficulties.

### Dropout {#dropout}

Dropout randomly sets some selected layer values to zero during training. This discourages the model from depending too much on one particular set of units.

With a dropout rate of 0.2, each value in that layer is dropped with probability 0.2 on that training use.

In the common inverted-dropout form, kept values are divided by the keep probability during training. Ordinary prediction uses the full layer without random dropping.

Dropout is not a rule to permanently delete the same 20 percent of units. The mask normally changes across training uses.

### L1 and L2 {#l1-and-l2}

Regularisation adds a cost or restriction to reduce overfitting.

```text
L1 penalty = lambda * sum(abs(weight))
L2 penalty = lambda * sum(weight^2)
```

For weights 2 and -1, the sums are three for L1 and five for L2. With lambda=0.1, penalties are 0.3 and 0.5.

L1 can encourage some weights to become zero. L2 discourages large weights more smoothly. The exact numerical convention may include a factor such as one-half.

### Compare {#compare}

| Method | Main work |
| --- | --- |
| Batch normalization | Adjust layer values using learned scale and suitable statistics |
| Dropout | Randomly omit selected values during training |
| L1 or L2 | Add weight-based penalties to the objective |

These methods can be combined carefully. They do not have identical purposes. Too much regularisation can underfit. Choose settings using validation data.

**For 10 to 15 marks:** Explain the requested method, give its formula or working, show a numerical example, compare training with prediction, and discuss benefits and limits.

Reference for train and prediction behaviour: [Keras BatchNormalization documentation](https://keras.io/api/layers/normalization_layers/batch_normalization/).
