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

# Element-wise multiplication
elementwise = A * B

# Matrix multiplication
matrix_mul = A @ B

# Print matrices
print("Matrix A:")
print(A)

print("\nMatrix B:")
print(B)