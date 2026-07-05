import numpy as np

# Create a 5x5 matrix of random integers between 1 and 100
arr = np.random.randint(1, 101, (5, 5))

# Print the original array
print("Original 5x5 Matrix:")
print(arr)

# Print diagonal elements
print("\nDiagonal Elements:")
print(np.diag(arr))