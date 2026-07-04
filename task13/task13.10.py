import numpy as np

print("===== Simple Statistics Calculator Using NumPy =====")

try:
    # Ask the user for the number of random values
    n = int(input("Enter how many random numbers you want to generate: "))

    if n <= 0:
        print("Please enter a positive number.")
    else:
        # Generate random numbers between 10 and 100
        arr = np.random.randint(10, 101, n)

        # Display the array
        print("\nGenerated Array:")
        print(arr)
        
         # Display statistics
        print("\n----- Statistics -----")
        print("Mean               :", np.mean(arr))
        print("Median             :", np.median(arr))
        print("Standard Deviation :", np.std(arr))
        print("Minimum Value      :", np.min(arr))
        print("Maximum Value      :", np.max(arr))
        
except:
    pass