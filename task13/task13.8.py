import numpy as np

# Create a 4x4 matrix of random integers between 1 and 100
matrix = np.random.randint(1, 101, (4, 4))

# Print the matrix
print("4x4 Random Integer Matrix:")
print(matrix)

# Print properties
print("\nShape:", matrix.shape)
print("Dimension (ndim):", matrix.ndim)
print("Total Number of Elements (size):", matrix.size)
print("Data Type:", matrix.dtype)
print("Minimum Value:", matrix.min())
print("Maximum Value:", matrix.max())