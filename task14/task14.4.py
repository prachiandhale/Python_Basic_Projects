import numpy as np

# Create a 1D array containing numbers from 1 to 24
arr = np.arange(1, 25)

# Print the original array
print("Original 1D Array:")
print(arr)
print("Shape:", arr.shape)

# Reshape into 4x6
array_4x6 = arr.reshape(4, 6)
print("\n4x6 Array:")
print(array_4x6)
print("Shape:", array_4x6.shape)

# Reshape into 3x8
array_3x8 = arr.reshape(3, 8)
print("\n3x8 Array:")
print(array_3x8)
print("Shape:", array_3x8.shape)