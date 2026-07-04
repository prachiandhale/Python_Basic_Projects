import numpy as np

# a) 10 equally spaced numbers between 0 and 5
array1 = np.linspace(0, 5, 10)

# b) 15 equally spaced numbers between 10 and 100
array2 = np.linspace(10, 100, 15)

# Print arrays and their lengths
print("a) 10 equally spaced numbers between 0 and 5:")
print(array1)
print("Length:", len(array1))

print("\nb) 15 equally spaced numbers between 10 and 100:")
print(array2)
print("Length:", len(array2))