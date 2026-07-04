import numpy as np

# a) 1D array of 10 random numbers between 0 and 1
array_rand = np.random.rand(10)

# b) 3x3 matrix of random numbers from standard normal distribution
array_randn = np.random.randn(3, 3)

# c) 4x5 array of random integers between 10 and 50
array_randint = np.random.randint(10, 51, (4, 5))

# Print arrays
print("a) 1D Array of 10 Random Numbers (0 to 1):")
print(array_rand)

print("\nb) 3x3 Matrix of Random Numbers (Standard Normal Distribution):")
print(array_randn)

print("\nc) 4x5 Array of Random Integers (10 to 50):")
print(array_randint)

