import numpy as np

# a) Create a 1D array
array_1d = np.array([10, 20, 30, 40, 50])

# b) Create a 3x3 2D array
array_2d = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

# Print 1D array
print("1D Array:")
print(array_1d)
print("Shape:", array_1d.shape)
print("Data Type:", array_1d.dtype)

# Print 2D array
print("\n2D Array:")
print(array_2d)
print("Shape:", array_2d.shape)
print("Data Type:", array_2d.dtype)