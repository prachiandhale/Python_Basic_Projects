import numpy as np

# Generate a 1D array of 20 random integers between 1 and 50
arr = np.random.randint(1, 51, 20)

# Print the array
print("Generated Array:")
print(arr)

# Print statistical information
print("\nMinimum Value:", np.min(arr))
print("Index of Minimum Value:", np.argmin(arr))

print("\nMaximum Value:", np.max(arr))
print("Index of Maximum Value:", np.argmax(arr))

print("\nSum of All Elements:", np.sum(arr))

print("Mean:", np.mean(arr))
print("Standard Deviation:", np.std(arr))