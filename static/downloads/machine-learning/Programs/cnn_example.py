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
