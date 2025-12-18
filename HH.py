import numpy as np
import tensorflow as tf
from tensorflow import keras
import matplotlib.pyplot as plt

# --- 1. Define the target function and generate data ---
def target_function(x):
    """The function f(x) = x^2 - 4x + 4, which is (x-2)^2."""
    return (x - 2)**2

# Generate x values in the specified range [0, 5]
# We'll use 200 points for training and 100 for evaluation
x_train = np.linspace(0, 5, 200)
x_test = np.linspace(0, 5, 100)

# Calculate the corresponding y values for the training data.
# We'll also add a small amount of random noise to simulate real-world data.
y_train = target_function(x_train) + np.random.normal(0, 0.1, x_train.shape)
y_test = target_function(x_test)

# --- 2. Design the Neural Network ---
# This is a Sequential model, meaning the layers are stacked linearly.
# The network architecture matches the user's request.
model = keras.Sequential([
    # Input layer. The input_shape is a tuple with a single element because we have one input feature (x).
    keras.Input(shape=(1,)),

    # First Hidden Layer: One neuron with ReLU activation.
    keras.layers.Dense(units=1, activation='relu'),

    # Second Hidden Layer: One neuron with ReLU activation.
    keras.layers.Dense(units=1, activation='relu'),

    # Output Layer: One neuron with a linear activation function.
    # Linear activation is ideal for regression problems, as it allows the output to be any real number.
    keras.layers.Dense(units=1, activation='linear')
])

# --- 3. Compile the Model ---
# We configure the learning process with an optimizer and a loss function.
# - Optimizer: 'adam' is a popular choice for gradient descent optimization.
# - Loss: 'mean_squared_error' (MSE) is a standard loss function for regression tasks.
#   It measures the average squared difference between the predicted and actual values.
model.compile(optimizer='adam', loss='mean_squared_error')

# Print a summary of the model architecture to confirm the design
model.summary()

# --- 4. Train the Model ---
# We train the model on our generated data for a number of 'epochs'.
# An epoch is one complete pass through the entire training dataset.
print("\nTraining the model...")
history = model.fit(x_train, y_train, epochs=200, verbose=0)
print("Training complete.")

# --- 5. Evaluate and Visualize the Results ---
# Use the trained model to predict y values for the test set
y_predicted = model.predict(x_test)

# Create a plot to compare the original function and the model's approximation
plt.figure(figsize=(10, 6))
plt.plot(x_test, y_test, 'o', label='Original Data (with noise)', markersize=4, color='gray', alpha=0.5)
plt.plot(x_test, target_function(x_test), '-', label='True Function $f(x)=x^2-4x+4$', linewidth=2, color='blue')
plt.plot(x_test, y_predicted, '-', label='NN Approximation', linewidth=3, color='red')
plt.title('Neural Network Approximation of $f(x)=x^2-4x+4$')
plt.xlabel('x')
plt.ylabel('y')
plt.legend()
plt.grid(True)
plt.show()
