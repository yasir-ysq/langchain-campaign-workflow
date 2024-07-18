import tensorflow as tf
import numpy as np

# Check if TensorFlow is using the GPU
print("Num GPUs Available: ", len(tf.config.experimental.list_physical_devices('GPU')))

# Simple model
model = tf.keras.models.Sequential([
    tf.keras.layers.Dense(128, activation='relu', input_shape=(784,)),
    tf.keras.layers.Dense(10, activation='softmax')
])

model.compile(optimizer='adam',
              loss='sparse_categorical_crossentropy',
              metrics=['accuracy'])

# Dummy data
x_train = np.random.random((60000, 784))
y_train = np.random.randint(10, size=(60000,))

# Train the model
model.fit(x_train, y_train, epochs=5)