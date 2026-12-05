---
title: "Unit 3 CNN and Transfer Learning"
sidebar_label: "Unit 3: CNN and Transfer Learning"
---

A CNN learns patterns from grid-like data such as images. This unit explains its layers, a code example, and ways to reuse learned features.

CNN layers and implementation together appear in all three papers. Their separate counts are in [01 Important Topics and Repeated Questions](./important-topics.md).

## Answer 1 CNN layers stride padding and pooling {#answer-1-cnn-layers-stride-padding-and-pooling}

**Study first:** CNN layer questions appear in 2 papers. Stride, subsampling, or pooling also appear in 2 papers.

**Question:** Define CNN and explain its layers and operations.

### Meaning {#meaning}

A **convolutional neural network**, or CNN, uses small learned filters to find patterns in data. A filter moves across an input and calculates a feature map.

In an image, early filters may detect simple patterns such as edges. Deeper layers combine learned features. The exact features depend on training.

### Basic flow {#basic-flow}

```text
Image → convolution → activation → pooling → more feature layers
      → flatten or global pooling → dense output → loss during training
```

### Input channels {#input-channels}

A greyscale image often has one channel. An RGB colour image has three channels: red, green, and blue.

A filter normally spans all input channels for its operation. The number of filters decides the number of output feature maps.

### Convolution {#convolution}

A small filter is applied to local patches using the same weights at different positions. This is called weight sharing.

For a 2 by 2 patch `[[1,2],[3,4]]` and filter `[[1,0],[0,1]]`, the simple elementwise sum is `1+4=5`, before any bias or activation. Deep-learning libraries commonly implement cross-correlation under the convolution layer name.

### Stride and padding {#stride-and-padding}

**Stride** is how far the filter moves each step. Stride one moves one position. A larger stride usually makes the output smaller.

**Padding** adds border values, often zeros. It controls output size and allows border positions to contribute in more filter placements.

For a square input and a dilation-one filter:

```text
output size = floor((N + 2P - F) / S) + 1
```

N is input size, P is padding on each side, F is filter size, and S is stride.

For N=7, F=3, P=0, S=2, output size is three.

### Pooling and subsampling {#pooling-and-subsampling}

Subsampling reduces the spatial size. Pooling is a common way to do this.

Max pooling keeps the largest value in each region. Average pooling keeps the average. For `[[1,2],[3,4]]`, a two-by-two max pool gives four; average pooling gives 2.5.

Pooling has no learned filter weights in its usual basic form. A strided convolution is another way to reduce size, but it has learned weights.

### Flatten dense output and loss {#flatten-dense-output-and-loss}

Flatten changes a height-width-channel block into one vector. It does not learn weights or average values. A 4 by 4 by 8 block becomes 128 values.

A dense layer connects its output units to all input values. The output layer fits the task. A loss compares predictions with targets during training.

### Benefits and limits {#benefits-and-limits}

Local filters and shared weights can use fewer parameters than full image-to-dense connections. But training still needs suitable data. A CNN is not automatically unchanged by every rotation, shift, or background change.

**For 10 to 15 marks:** Define CNN, draw the flow, explain each layer, give size and pooling calculations, and discuss benefits and limits.

## Answer 2 Building a CNN with TensorFlow and Keras {#answer-2-building-a-cnn-with-tensorflow-and-keras}

**Study next:** Implementation appears in November 2022 and November 2023.

**Question:** Give the steps and code for building a CNN.

### Task and data {#task-and-data}

This example builds a classifier for 28 by 28 greyscale images with ten classes. Each label is an integer from zero to nine.

TensorFlow is a machine-learning library. Its Keras API provides layers and training tools. An API is the set of names we call to use a tool.

### Steps {#steps}

1. Prepare images and labels.
2. Split training, validation, and test data.
3. Scale pixels using a suitable rule, such as dividing 0-to-255 values by 255.
4. Add an input channel dimension if needed.
5. Build feature layers and a classifier.
6. Choose optimiser, loss, and metrics.
7. Fit on training data and monitor validation results.
8. Use the test set for the final check.

### Code {#code}

```python
import tensorflow as tf


def make_model():
    model = tf.keras.Sequential([
        tf.keras.Input(shape=(28, 28, 1)),
        tf.keras.layers.Conv2D(8, 3, activation="relu"),
        tf.keras.layers.MaxPooling2D(2),
        tf.keras.layers.Conv2D(16, 3, activation="relu"),
        tf.keras.layers.MaxPooling2D(2),
        tf.keras.layers.Flatten(),
        tf.keras.layers.Dense(32, activation="relu"),
        tf.keras.layers.Dense(10)
    ])
    model.compile(
        optimizer="adam",
        loss=tf.keras.losses.SparseCategoricalCrossentropy(
            from_logits=True
        ),
        metrics=["accuracy"]
    )
    return model


def train_and_test(x_train, y_train, x_val, y_val, x_test, y_test):
    model = make_model()
    model.fit(x_train, y_train, epochs=5, batch_size=32,
              validation_data=(x_val, y_val), verbose=0)
    return model.evaluate(x_test, y_test, verbose=0)


if __name__ == "__main__":
    model = make_model()
    print(model.output_shape)
```

The construction-only output is `(None, 10)`. None means the batch size is not fixed. To train, call `train_and_test` with prepared image and label arrays. The function is not called in the construction-only run.

### Layer sizes {#layer-sizes}

| Layer | Output shape without batch size |
| --- | --- |
| Input | 28 by 28 by 1 |
| First convolution | 26 by 26 by 8 |
| First pool | 13 by 13 by 8 |
| Second convolution | 11 by 11 by 16 |
| Second pool | 5 by 5 by 16 |
| Flatten | 400 |
| Hidden dense | 32 |
| Output | 10 |

The final layer gives raw scores called logits. `from_logits=True` tells the loss to interpret them correctly. Do not add softmax and still claim the same raw-score setup without changing the explanation.

Accuracy after training depends on real data and settings. The notes do not invent a measured score.

**For 10 to 15 marks:** Explain data preparation, give the build-and-train steps, write the model code, explain layer sizes and loss, and describe final testing.

Reference for the API pattern: [TensorFlow CNN tutorial](https://www.tensorflow.org/tutorials/images/cnn). TensorFlow is not installed here, so this example was checked for syntax and documented API use, not executed.

## Answer 3 Inception network and one by one convolution {#answer-3-inception-network-and-one-by-one-convolution}

**Study next:** Inception was asked in May 2024. One-by-one convolution is in the syllabus.

**Question:** Explain an Inception network with a diagram.

### Meaning {#meaning-1}

An Inception block applies several feature operations to the same input. It then joins their outputs along the channel direction.

Different filter sizes can capture different local patterns. A pooling branch gives another view. The branches must have matching height and width before joining.

### Classic block idea {#classic-block-idea}

```text
                     Input
             /         |          |          \
           1x1        1x1         1x1        3x3 pool
            |          |           |          |
          output      3x3         5x5         1x1
             \         |          |          /
                join output channels
```

This shows a common early Inception-style design. Later Inception versions change the details. Use the version named in the question if one is given.

Reference for the original design: [Going Deeper with Convolutions](https://arxiv.org/abs/1409.4842).

### Why use one by one filters {#why-use-one-by-one-filters}

A one-by-one convolution looks at one spatial position but mixes its channel values. It can reduce the number of channels before a more expensive larger filter.

For input 32 by 32 by 64, sixteen one-by-one filters can produce 32 by 32 by 16 at stride one. This reduces channels, not height and width.

With biases, the parameter count is `1*1*64*16 + 16 = 1040`.

### Why reducing channels helps {#why-reducing-channels-helps}

A three-by-three layer with 64 input channels and 32 filters needs `3*3*64*32=18432` filter weights.

If a one-by-one layer first reduces the channels to 16, the three-by-three part uses `3*3*16*32=4608` weights. Count the reduction layer too when comparing full blocks.

A one-by-one layer followed by an activation can also add nonlinear feature mixing.

### Working steps {#working-steps}

Send the same input to all branches. Apply each branch's operations. Use suitable padding and stride to preserve matching spatial sizes. Join all branch outputs by channels. Send the result to later blocks.

Joining channels is not the same as adding all branch values together. If branches output 16, 32, and 8 channels, concatenation gives 56 channels.

### Benefits and limits {#benefits-and-limits-1}

The block can combine several feature scales and use computation more carefully. But the design is more complex than one simple layer. Branch sizes and channel counts need choosing. Lower parameter count alone does not promise better accuracy.

**For 10 to 15 marks:** Define the idea, draw the branches, explain one-by-one convolution and channel reduction, show the parameter example, and give benefits and limits.

## Answer 4 Transfer learning and one shot learning {#answer-4-transfer-learning-and-one-shot-learning}

**Study next:** Both are asked together in November 2022.

**Question:** Explain transfer learning and one-shot learning with examples.

### Transfer learning {#transfer-learning}

Transfer learning uses knowledge from one task or data setting to help another. A common image example starts from a model trained on many images.

Early learned features may be useful for a new image task. We reuse suitable layers and train a new output layer. We may then fine-tune some earlier layers.

**Fine-tuning** means continuing training on the new task, often with a small learning rate.

### Steps {#steps-1}

1. Choose a suitable pretrained model.
2. Prepare inputs in the format it expects.
3. Replace or adapt the task-specific output.
4. Freeze selected old layers at first if useful.
5. Train the new parts.
6. Optionally unfreeze and fine-tune carefully.
7. Evaluate on held-out target-task data.

A frozen layer's trainable weights are not updated. Special stateful layers, such as batch normalization, need attention to their training mode too.

### Example {#example}

A model trained to recognise many object types may provide useful image features for classifying a small set of plant images. The new output labels differ from the original task.

It can save training time and reduce the amount of labelled target data needed. But a very different source task can transfer poorly. This is sometimes called negative transfer.

### One shot learning {#one-shot-learning}

One-shot learning aims to learn or recognise a new class from one labelled example for that class.

It does not usually mean learning every useful feature from one example and no earlier information. A model may first learn a good comparison space from many other examples.

### Example and working {#example-and-working}

A trained feature model turns images into vectors. We give one example of a new object class. A new image is compared with that example in the learned space.

A suitable similarity rule decides whether they match. Some methods learn this comparison using paired examples during earlier training.

### Comparison {#comparison}

| Point | Transfer learning | One shot learning |
| --- | --- | --- |
| Main idea | Reuse learned knowledge | Learn or recognise a new class from one labelled example |
| Target examples | Can be few or many | One per new class in the stated setting |
| Prior training | Often important | Often important |
| Relation | Can support one-shot tasks | Can use transferred representations |

### Limits {#limits}

A single target example may be unusual or noisy. Similarity features may fail under new conditions. One-shot performance must be tested on suitable new classes, not only classes already seen during training.

**For 10 to 15 marks:** Define both, give transfer steps, explain one-shot comparison, give separate examples, compare them, and discuss limits.

## Answer 5 Dimension reduction {#answer-5-dimension-reduction}

**Study next:** Asked in May 2024 Q5b.

**Question:** Explain dimension reduction, its methods, uses, and limits.

### Meaning {#meaning-2}

A dimension is one feature or coordinate. Dimension reduction represents data with fewer features while trying to keep useful information.

A data set may have hundreds of inputs. Some may repeat information or contain little useful signal. Fewer dimensions can make some tasks easier.

### Two main forms {#two-main-forms}

**Feature selection** keeps a chosen subset of original features. For example, keep five useful columns from twenty.

**Feature extraction** creates new features from old ones. For example, combine several related measurements into a smaller set of components.

These are different. A new component may not correspond to one old column.

### PCA idea {#pca-idea}

Principal Component Analysis, or **PCA**, is a common linear method. It finds directions of large variation in centred data.

Steps: centre the training data, find principal directions, choose some of them, and project the data onto those directions.

If feature units differ strongly, suitable scaling may be needed first. Fit the preprocessing and PCA using training data, then apply the same saved transformation to new data.

### Example {#example-1}

Suppose two features are always x and 2x. The points lie on one line in two-dimensional space. One coordinate along that line can describe their position, so there is repeated information.

If data lie close to a line rather than exactly on it, a one-component representation loses some small variation. Whether that loss is acceptable depends on the task.

### Other methods {#other-methods}

An autoencoder can learn a nonlinear representation. Some methods are mainly useful for viewing data in two or three dimensions. Their picture may not preserve all original distances.

A CNN can reduce spatial size with pooling or stride. That is a related size-reduction operation, but not identical to every feature-space dimension-reduction method.

### Benefits {#benefits}

Fewer features can reduce storage and computation. They can help some distance-based methods, reduce repeated information, and make visualisation possible.

### Limits {#limits-1}

Useful information may be lost. Large variance does not always mean high prediction value. PCA does not use class labels in its basic form.

New components may be harder to interpret than original features. Choose the number of dimensions using the task and validation results, rather than only making the data as small as possible.

**For 10 to 15 marks:** Define dimension reduction, compare selection and extraction, give PCA steps and the line example, mention other methods, and explain benefits and limits.
