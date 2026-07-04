import numpy as np

# Create vectors
v1 = np.array([2, 4, 6, 8])
v2 = np.array([1, 3, 5, 7])

# Addition
addition = v1 + v2

# Subtraction
subtraction = v1 - v2

# Element-wise multiplication
multiplication = v1 * v2

# Dot product
dot_product = np.dot(v1, v2)

# Print results
print("Vector 1:", v1)
print("Vector 2:", v2)

print("\nAddition:")
print(addition)

print("\nSubtraction:")
print(subtraction)

print("\nElement-wise Multiplication:")
print(multiplication)

print("\nDot Product:")
print(dot_product)
