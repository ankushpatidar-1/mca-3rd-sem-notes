---
title: "Easy meanings of ML exam words"
sidebar_label: "Easy word meanings"
---

Read the short meaning first. Then use the matching unit answer for a full example.

## Basic words {#basic-words}

| Word | Easy meaning |
| --- | --- |
| Define | Give the meaning |
| Explain | Tell how or why it works |
| Illustrate | Show an example |
| Compare | Show what is the same and different |
| Scope | Where and how a method can be used |
| Limitation | A point where a method can fail or be less useful |
| Model | A rule or calculation used to give an answer |
| Feature | One input detail |
| Label or target | The wanted answer supplied for an example |
| Parameter | A model value learned during training, such as a weight |
| Hyperparameter | A setting we choose, such as learning rate |
| Prediction | The model's answer for an input |
| Generalisation | Working usefully on new cases |
| Overfitting | Fits training cases too closely and works poorly on new ones |
| Underfitting | Misses useful patterns because the model or training is insufficient |

## Data and learning {#data-and-learning}

| Word | Easy meaning |
| --- | --- |
| Supervised | Learn from examples with target answers |
| Unsupervised | Find structure without the task's answer labels |
| Regression | Predict a numeric amount |
| Classification | Predict a class |
| Cluster | A group of similar cases |
| Centroid | Mean centre of a cluster in K-means |
| Euclidean distance | Straight-line distance; absolute difference for one number |
| Hypothesis | A possible model |
| Hypothesis space | Models the learner is allowed to choose from |
| Inductive bias | Assumptions that guide learning and new predictions |
| Preprocessing | Prepare data before model use |
| Normalization | Rescale values under a chosen rule |
| Standardisation | Subtract the mean and divide by standard deviation |
| Mean | Average |
| Variance | Average squared distance from the mean under the stated rule |
| Standard deviation | Square root of variance |
| Distribution | How values or probabilities are spread |
| Augmentation | Make suitable changed training examples |
| Training data | Examples used to fit the model |
| Validation data | Examples used to choose settings |
| Test data | Held-out examples for the final check |
| Data leakage | Information enters training or choices from places meant to stay separate |
| Visualisation | Show data using charts |
| Correlation | A measured relation between changes in variables |
| Outlier | A value far from the usual pattern |
| Dimension | One feature or coordinate |
| PCA | A linear method that keeps directions of large variation |

## Neural networks {#neural-networks}

| Word | Easy meaning |
| --- | --- |
| Neuron | One calculation unit |
| Weight | A number controlling an input's influence |
| Bias in a neuron | An extra added value |
| Layer | A group or stage of calculations |
| Activation | Function that changes a unit's sum into output |
| Linear | Uses a weighted input sum, possibly with an added value in common ML usage |
| Nonlinear | Can represent patterns beyond that single straight-line form |
| Loss | A score for prediction error |
| Gradient | How loss changes with model values |
| Derivative | Local rate of change |
| Learning rate | Step size for updates |
| Gradient descent | Update values against the gradient |
| Backpropagation | Calculate gradients backwards through the network |
| Chain rule | Link derivatives through connected calculations |
| Batch | Examples used together in an update |
| Epoch | One pass through the training data |
| Initialisation | Give starting values |
| Momentum | Use some earlier update direction to smooth progress |
| Vanishing gradient | Gradient becomes very small through many steps |
| Exploding gradient | Gradient becomes very large |
| Clipping | Limit a value or vector size |
| Autoencoder | Model trained to rebuild its input |
| Encoder | Makes a representation from input |
| Decoder | Makes output from a representation |
| Latent code | Learned internal representation |
| Bottleneck | A restricted middle part |
| Reconstruction | Rebuilt input |
| Regularisation | A restriction or penalty intended to reduce overfitting |
| Dropout | Randomly omit selected layer values during training |

## CNN and sequences {#cnn-and-sequences}

| Word | Easy meaning |
| --- | --- |
| Convolution | Apply a shared filter across local input regions |
| Filter or kernel in CNN | Small set of learned weights |
| Channel | One input or feature-map component at each position |
| Stride | How far a filter moves per step |
| Padding | Extra border values |
| Pooling | Summarise local regions, such as by maximum |
| Subsampling | Reduce the number of spatial positions |
| Flatten | Turn a block of values into one vector |
| Dense layer | Connect outputs to all its input values |
| Logits | Raw classification scores before probability conversion |
| Transfer learning | Reuse learned knowledge for a new task |
| Fine-tune | Continue training on a new task |
| One shot | One labelled example for each new class in the stated setting |
| RNN | A network that carries state through a sequence |
| Hidden state | Saved internal sequence information |
| Gate | Learned control for how information flows |
| LSTM | A gated recurrent design with a cell state |
| GRU | A gated recurrent design using update and reset gates |
| Beam width | Number of partial outputs kept in beam search |
| Attention | Weight input parts according to current relevance |
| N-gram | N consecutive tokens |
| Token | A word or another chosen text unit |
| Brevity penalty | Score reduction for an output that is too short |

## Reinforcement learning {#reinforcement-learning}

| Word | Easy meaning |
| --- | --- |
| Agent | The action chooser |
| Environment | The system or world it acts in |
| State | Current situation description |
| Action | A choice the agent can make |
| Reward | Numeric feedback |
| Return | Total future reward under the stated discount rule |
| Policy | Rule for choosing actions |
| Value | Expected future return |
| Discount factor | Controls weight given to later rewards |
| Exploration | Try actions to learn more |
| Exploitation | Use what currently looks best |
| MDP | A state-action model with transitions and rewards |
| Markov property | Current state is enough for next-step prediction given the action |
| Deterministic | Same stated inputs give a fixed result |
| Bellman equation | Relates value to immediate reward and later value |
| Value iteration | Repeatedly update values using best-action backups |
| Policy iteration | Evaluate a policy, improve it, and repeat |
| Q value | Value of taking an action in a state |
| On policy | Learn about the policy used to choose behaviour in the stated method |
| Off policy | Learn about a target policy that may differ from behaviour |
| Terminal | An ending state with no later return in the stated task |
| Actor | Part that chooses actions |
| Critic | Part that estimates value or choice quality |

## SVM Bayes and uses {#svm-bayes-and-uses}

| Word | Easy meaning |
| --- | --- |
| Vector | An ordered group of numeric values |
| Dot product | Multiply matching vector entries and add |
| Norm | Vector length |
| Hyperplane | A linear boundary in a feature space |
| Margin | Gap from or between supporting boundaries; state the convention |
| Support vector | Training example involved in determining the SVM boundary |
| Kernel in SVM | An inner-product rule in a feature space |
| Prior | Belief before the new data |
| Likelihood | Chance of the data under a model |
| Posterior | Updated belief after the data |
| Evidence | Observed information, or its total probability in Bayes's formula |
| MAP | Choose the model with the largest posterior |
| Speech recognition | Sound to text |
| Speech synthesis | Text to sound |
| Segmentation | Give labels to image regions or pixels |
| Benchmark | A shared test setting for comparison |
| Top five | Correct class appears among the first five predictions |
