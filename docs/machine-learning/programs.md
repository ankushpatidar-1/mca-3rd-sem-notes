---
title: "ML practice programs"
sidebar_label: "Practice programs"
---

Download the [complete notes and programs ZIP](./downloads.md) and extract it before running these examples. Some programs also need the files beside the notes.

Run the number examples from this folder:

```bash
python3 worked_examples.py
```

They use standard Python. They show K-means, Q-learning and SARSA updates, SVM margin, and the BLEU-1 illustration.

The K-means function is for these small one-dimensional examples. It gives a distance tie to the earlier centre. An empty group keeps its old centre. These rules are choices for the example.

`cnn_example.py` needs TensorFlow. If TensorFlow is available, running it builds the model and prints `(None, 10)`. It does not download data or start training.

To train, import its `train_and_test` function and supply prepared arrays. Images must have shape `(number_of_images, 28, 28, 1)`. Labels are integers from 0 to 9. Use separate training, validation, and test arrays. See Unit 3 for the explanation.

TensorFlow is not installed in the session that made these notes. The CNN code was checked but not executed there.
