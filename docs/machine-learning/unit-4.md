---
title: "Unit 4 RNN and Reinforcement Learning"
sidebar_label: "Unit 4: RNN and Reinforcement Learning"
---

This unit has sequence models and reward-based learning. Learn the meaning of each symbol before using a formula.

## Answer 1 Recurrent neural networks LSTM and GRU {#answer-1-recurrent-neural-networks-lstm-and-gru}

**Study next:** RNN working and types were asked in November 2022. LSTM and GRU are named in the syllabus.

**Question:** Explain an RNN, its types, and its memory problem.

### Meaning {#meaning}

A recurrent neural network, or **RNN**, processes a sequence one step at a time. A sequence is ordered data, such as words or sound frames.

It keeps a hidden state that carries information from earlier steps. The same network weights are reused across time steps.

```text
x1 → RNN → h1
x2 + h1 → RNN → h2
x3 + h2 → RNN → h3
```

A simple update is `h_t=tanh(Wx*x_t + Wh*h_previous + b)`. Here x_t is the current input and h_previous is the earlier hidden state. The W terms are learned weight matrices.

### Example {#example}

In “the book was very good”, later words help decide the review's meaning. The hidden state can carry earlier word information while the model reads the next word.

The model does not save every earlier word perfectly. What it keeps depends on training and its structure.

### Input-output types {#input-output-types}

| Type | Example |
| --- | --- |
| Many inputs to one output | A whole review to one class |
| One starting input to many outputs | An image representation to a caption |
| Many to many at matching steps | A label for each word |
| Sequence to sequence | Translate a sentence into a different-length sentence |

These are task layouts. They are not separate guarantees of how well memory works.

### Training problem {#training-problem}

Backpropagation through time follows gradients across the unfolded sequence. Repeated multiplication can make gradients very small or very large.

Small gradients make distant dependencies hard to learn. Large ones can cause unstable updates. Clipping limits very large gradient sizes. Gated units can help information flow.

### LSTM {#lstm}

Long Short-Term Memory, or **LSTM**, has a cell state and gates. A gate is a learned control value, commonly between zero and one.

The forget gate controls how much old cell information remains. The input gate controls how much new candidate information is added. The output gate controls what part is used for the hidden output.

This gives a useful route for carrying information across steps. It helps with long dependencies but does not guarantee perfect unlimited memory.

### GRU {#gru}

A Gated Recurrent Unit, or **GRU**, uses update and reset gates with a simpler state structure. The update gate balances old state and new candidate information. The reset gate changes how past state affects the candidate.

It often has fewer parameters than a comparable LSTM. Which works better depends on the task and settings.

### Uses and limits {#uses-and-limits}

Sequence models are used in speech, text, and time-series tasks. Recurrent steps can be slow to process across long sequences. LSTM and GRU add useful control but still need suitable data and evaluation.

**For 10 to 15 marks:** Define RNN and its state, draw the time flow, explain types and training problems, then compare plain RNN, LSTM, and GRU.

## Answer 2 Translation beam search attention and BLEU {#answer-2-translation-beam-search-attention-and-bleu}

**Study next:** BLEU was asked in November 2022. The other terms are related syllabus topics.

**Question:** Explain BLEU and how sequence translation chooses and checks an output.

### Translation model {#translation-model}

A sequence-to-sequence model reads a source sentence and produces a target sentence. An encoder represents the source. A decoder predicts output words one at a time.

At each step, the decoder gives scores or probabilities for possible next tokens. A token may be a word or a smaller text piece.

### Greedy and beam search {#greedy-and-beam-search}

Greedy decoding keeps the highest-scoring next token at each step. It can miss a better full sentence.

Beam search keeps B partial outputs at each step. B is the **beam width**.

Expand the kept outputs with possible next tokens. Score the extensions. Keep the best B according to the chosen scoring rule. Continue until an appropriate stopping rule is met.

Width one gives the usual greedy version. A wider beam uses more memory and work. It does not guarantee better real translation quality. Length handling and stopping rules also matter.

### Attention {#attention}

Attention lets the decoder use different source positions for different output steps.

It calculates relevance scores, turns them into weights, and forms a weighted source summary. For source vectors `(1,0)` and `(0,1)` with weights 0.2 and 0.8, the summary is `(0.2,0.8)`.

The weights sum to one in the common softmax form. This helps avoid relying only on one fixed source summary.

### BLEU meaning {#bleu-meaning}

BLEU is an automatic translation score. It compares a candidate translation with one or more reference translations using matching token groups.

An n-gram is a group of N consecutive tokens. A unigram has one token and a bigram has two.

BLEU uses modified precision. Matching counts are clipped so repeating the same word cannot earn unlimited credit. A brevity penalty reduces the score for outputs that are too short.

### Formula {#formula}

```text
BLEU = BP * exp(sum of w_n * log(p_n))
```

p_n is modified n-gram precision. The weights usually sum to one. For candidate length c and effective reference length r:

```text
BP = 1, when c > r
BP = exp(1-r/c), when 0 < c <= r
```

### Small BLEU one illustration {#small-bleu-one-illustration}

Candidate: “the cat is here”. Reference: “the cat is right here”. All four candidate words match, so unigram precision is one. c=4 and r=5.

The brevity penalty is `exp(-0.25)=0.7788`. The BLEU-1 score for this illustration is 0.7788. This is not a full BLEU-4 calculation.

### Limits {#limits}

Correct translations can use different wording. High token overlap does not prove full meaning is correct. Standard corpus BLEU combines counts across the corpus; it is not simply the average of sentence scores. Smoothing and tokenisation choices can change reported scores.

**For 10 to 15 marks:** Define the translation flow, explain beam width and attention, give BLEU's parts and formula, solve the small example, and discuss limits.

Reference for BLEU: [the original BLEU paper](https://aclanthology.org/P02-1040/).

## Answer 3 Reinforcement learning framework and MDP {#answer-3-reinforcement-learning-framework-and-mdp}

**Study next:** RL framework appears in 2 papers. MDP was directly asked in May 2024.

**Question:** Explain reinforcement learning, its framework, and a Markov decision process.

### Meaning {#meaning-1}

Reinforcement learning, or **RL**, learns action choices through interaction and reward.

An **agent** chooses an action. The **environment** responds with a new state and reward. The aim is to increase long-term return, not only the next reward.

```text
Agent ──action──> Environment
Agent <──new state and reward── Environment
```

### Main terms {#main-terms}

| Term | Easy meaning |
| --- | --- |
| State | Information describing the current situation |
| Action | A choice the agent can make |
| Reward | Feedback number from a step |
| Policy | Rule for choosing actions |
| Return | Total reward over time, possibly discounted |
| Value | Expected future return |
| Episode | One run from a start to an ending condition |

### Example {#example-1}

A robot moves through a small grid. Reaching a goal gives a reward. Each move can have a small cost. The robot learns which actions lead to a useful overall route.

It may need to try unfamiliar moves to learn. This is **exploration**. Choosing the action currently thought best is **exploitation**.

Too little exploration can miss good actions. Too much can waste reward after enough has been learned.

### MDP {#mdp}

A Markov decision process, or **MDP**, is a mathematical model for this kind of decision task.

It has states S, actions A, transition probabilities P, reward rules R, and usually a discount factor gamma.

`P(s'|s,a)` gives the chance of next state s' after action a in state s.

The **Markov property** means the current state contains the information needed to predict the next-step distribution given the action. We do not separately need the full earlier history under this state model.

If important past information is missing from the state, that assumption can fail.

### Return and discount {#return-and-discount}

```text
G_t = R_(t+1) + gamma*R_(t+2) + gamma^2*R_(t+3) + ...
```

For many discounted tasks, gamma is from zero up to but below one. Gamma zero values only the immediate reward. A value nearer one gives more weight to later rewards.

Some finite episodic tasks use gamma one with suitable ending conditions.

### Learning and planning {#learning-and-planning}

A model-based method uses or learns transition and reward information. A model-free method can learn values or policies from experience without an explicit full transition table.

RL differs from ordinary supervised learning: a correct action label is not supplied for every state, and rewards may be delayed.

**For 10 to 15 marks:** Define RL, draw the loop, explain terms and exploration, define MDP parts and the Markov property, and give a small task example.

## Answer 4 Bellman equations value iteration and policy iteration {#answer-4-bellman-equations-value-iteration-and-policy-iteration}

**Study next:** Bellman equations appear in 2 papers. The iteration methods are asked in May 2024.

**Question:** Explain Bellman equations and compare value iteration with policy iteration.

### Meaning {#meaning-2}

A value measures expected future return. A Bellman equation relates a state's value to the immediate reward and the value of what comes next.

Let `V_pi(s)` be the expected return from state s when following policy pi.

### Policy evaluation equation {#policy-evaluation-equation}

```text
V_pi(s) = sum over a of pi(a|s) *
          sum over s' of P(s'|s,a) *
          [R(s,a,s') + gamma*V_pi(s')]
```

The outer sum accounts for actions the policy may choose. The inner sum accounts for possible next states.

R here is expected immediate reward for that transition. Terminal states have no later return in this example.

### Optimal value equation {#optimal-value-equation}

```text
V_star(s) = max over a of
            sum over s' of P(s'|s,a) *
            [R(s,a,s') + gamma*V_star(s')]
```

The max selects the best expected action value. The star marks the optimal value under the stated model.

### Small task {#small-task}

At S, Finish gives reward two and ends. Go gives reward zero and moves to T. At T, Finish gives reward five and ends. Gamma is 0.9.

T has value five. At S, Finish has value two. Go has value `0 + 0.9*5 = 4.5`. So the best action at S is Go.

### Value iteration {#value-iteration}

Start with a value estimate and repeatedly apply the max update. For this example, use zero initial values:

| Round | V(S) | V(T) |
| --- | --- | --- |
| Initial | 0 | 0 |
| 1, using old values | 2 | 5 |
| 2, using old values | 4.5 | 5 |
| 3 | 4.5 | 5 |

Once values are good enough, choose the best action from their one-step lookahead scores.

### Policy iteration {#policy-iteration}

Start with a policy. First evaluate that fixed policy. Then improve it by choosing better actions using those values. Repeat until no improvement is needed.

If the first policy finishes immediately at S, its values are S=2 and T=5. Improvement sees that Go gives 4.5 at S. The policy changes to Go, and its evaluation gives S=4.5.

### Comparison {#comparison}

| Point | Value iteration | Policy iteration |
| --- | --- | --- |
| Main work | Repeated optimal-value backups | Alternate policy evaluation and improvement |
| Policy evaluation | Not fully separate each round | A separate stage |
| Output | Values and a derived policy | An improved policy and its values |

### Uses and limits {#uses-and-limits-1}

These methods solve known finite MDPs under suitable conditions. Standard discounted finite cases have useful convergence guarantees. They need access to the model and can be costly for very large state spaces.

**For 10 to 15 marks:** Explain value, write and explain both Bellman equations, solve the task, trace value iteration, and compare policy iteration.

## Answer 5 Q learning SARSA and actor critic {#answer-5-q-learning-sarsa-and-actor-critic}

**Study next:** Q-learning appears in 2 papers. SARSA appears in November 2022. Actor-critic is a supporting syllabus topic.

**Question:** Give Q-learning and SARSA algorithms and explain how they differ.

### Q value {#q-value}

`Q(s,a)` estimates future return when action a is taken in state s. A table can keep one value for each state-action pair in a small task.

The agent collects a state, action, reward, next state, and possibly a next action.

### Q learning update {#q-learning-update}

```text
Q(s,a) ← Q(s,a) + alpha *
         [r + gamma*max_a' Q(s',a') - Q(s,a)]
```

Alpha is the learning rate. Gamma is the discount factor. The max term uses the best estimated next action, even if the agent actually chooses a different one while exploring.

For a terminal next state, the future term is zero.

### Steps {#steps}

1. Start a Q table and choose an initial state.
2. Choose an action, allowing exploration.
3. Perform it and observe reward and next state.
4. Apply the Q-learning update.
5. Move to the next state and repeat.
6. Start new episodes as needed.

For a deterministic task, the same state-action pair has a fixed next result and reward. The update still applies. If alpha is one, it directly replaces Q with the current target. Smaller alpha averages new information with earlier values.

### Worked Q update {#worked-q-update}

Let old Q=2, reward=3, gamma=0.9, maximum next Q=5, and alpha=0.1.

```text
target = 3 + 0.9*5 = 7.5
new Q = 2 + 0.1*(7.5-2) = 2.55
```

### SARSA {#sarsa}

SARSA uses the next action actually selected by the current policy:

```text
Q(s,a) ← Q(s,a) + alpha *
         [r + gamma*Q(s',a') - Q(s,a)]
```

Its name comes from State, Action, Reward, next State, next Action.

Choose the first action. Perform it, observe the result, and choose the next action. Use that next action in the update. Then continue with it.

If the chosen next action has Q=1 in the previous numerical setup, the target is 3.9 and new Q is `2 + 0.1*(3.9-2)=2.19`.

### Main difference {#main-difference}

Q-learning learns towards the greedy best-action target. It is called **off-policy** in this setting. SARSA learns the value of the behaviour policy, including its exploration. It is called **on-policy**.

A common exploration rule is epsilon-greedy: usually choose a best action, but sometimes try another. SARSA's target reflects the chosen exploratory action.

### Actor critic {#actor-critic}

An actor-critic method has an actor that chooses actions and a critic that estimates value or the quality of choices. The critic's feedback helps update the actor.

It is not simply another name for a Q table. Many designs exist, especially for larger tasks.

### Limits {#limits-1}

Large state-action tables can be impractical. Learning needs enough useful experience. Rewards must fit the true task. Standard tabular convergence results need conditions such as suitable learning rates and enough visits; arbitrary updates do not guarantee success.

**For 10 to 15 marks:** Define Q, give both formulas and algorithms, explain terminal steps, solve the numeric updates, compare policies, and add actor-critic if asked.

Reference for Bellman, SARSA, and Q-learning: [Sutton and Barto reinforcement-learning text](https://web.stanford.edu/class/psych209/Readings/SuttonBartoIPRLBook2ndEd.pdf).
