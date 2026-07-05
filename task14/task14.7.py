import numpy as np

# Create arrays
a = np.array([10, 20, 30, 40])
b = np.array([1, 2, 3, 4])

# Perform arithmetic operations
addition = a + b
subtraction = a - b
multiplication = a * b
division = a / b
power = a ** b
modulo = a % b

# Print arrays
print("Array a:")
print(a)

print("\nArray b:")
print(b)

# Print results
print("\nAddition:")
print(addition)

print("\nSubtraction:")
print(subtraction)

print("\nMultiplication:")
print(multiplication)

print("\nDivision:")
print(division)

print("\nElement-wise Power (a ** b):")
print(power)

print("\nModulo Operation (a % b):")
print(modulo)