import numpy as np

# Generate a 6x6 matrix of random numbers using np.random.randn()
matrix = np.random.randn(6, 6)

# Print the original matrix
print("Original 6x6 Matrix:")
print(matrix)

# Print properties
print("\nShape:", matrix.shape)
print("Size:", matrix.size)
print("Data Type:", matrix.dtype)

# Find the index of maximum and minimum values
print("\nIndex of Maximum Value:", np.unravel_index(np.argmax(matrix), matrix.shape))
print("Index of Minimum Value:", np.unravel_index(np.argmin(matrix), matrix.shape))

# Extract the top-left 3x3 submatrix
print("\nTop-Left 3x3 Submatrix:")
print(matrix[:3, :3])

# Replace all negative numbers with their absolute value
matrix[matrix < 0] = np.abs(matrix[matrix < 0])

# Print the modified matrix
print("\nModified Matrix (Negative Values Replaced with Absolute Values):")
print(matrix)

# Print the mean of the modified matrix
print("\nMean of the Modified Matrix:", np.mean(matrix))