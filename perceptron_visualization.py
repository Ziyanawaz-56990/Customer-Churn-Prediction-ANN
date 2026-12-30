
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import Perceptron

# 1. Create a simple dataset with two features
X = np.array([
    [1, 1],
    [2, 1],
    [2, 2],
    [3, 2],
    [4, 4],
    [5, 4],
    [5, 5],
    [6, 5]
])

# 2. Assign class labels
y = np.array([0, 0, 0, 0, 1, 1, 1, 1])

# 3. Create and train the perceptron
model = Perceptron()
model.fit(X, y)

# 4. Plot the data points
plt.scatter(X[y == 0, 0], X[y == 0, 1],
            color="blue", label="Class 0")

plt.scatter(X[y == 1, 0], X[y == 1, 1],
            color="red", label="Class 1")

# 5. Calculate the decision boundary
w1, w2 = model.coef_[0]
b = model.intercept_[0]

x_values = np.linspace(0, 7, 100)
y_values = -(w1 * x_values + b) / w2

# 6. Draw the decision boundary
plt.plot(x_values, y_values, color="green",
         label="Decision Boundary")

# 7. Add graph details
plt.xlabel("Feature 1")
plt.ylabel("Feature 2")
plt.title("Perceptron Classification")
plt.legend()
plt.grid(True)

# 8. Display the graph
plt.show()
