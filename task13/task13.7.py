import numpy as np

# Create matrices
A = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

B = np.array([
    [9, 8, 7],
    [6, 5, 4],
    [3, 2, 1]
])

# Matrix Addition
addition = A + B

# Matrix Multiplication
matrix_multiplication = A @ B

# Element-wise Multiplication
elementwise_multiplication = A * B
