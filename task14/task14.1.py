import numpy as np

# Create a 5x6 array of random integers between 10 and 100
array = np.random.randint(10, 101, (5, 6))

# Print the array
print("2D Array:")
print(array)

# Print array properties
print("\nShape:", array.shape)
print("Total Number of Elements (Size):", array.size)
print("Data Type (dtype):", array.dtype)