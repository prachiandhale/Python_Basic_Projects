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
        
         # Reshape into a 2D array if possible
        print("\n----- Reshaped Matrix -----")

        if n % 2 == 0:
            matrix = arr.reshape(2, n // 2)
            print(matrix)

            print("\nRow-wise Sum:")
            print(np.sum(matrix, axis=1))

        elif n % 3 == 0:
            matrix = arr.reshape(3, n // 3)
            print(matrix)

            print("\nRow-wise Sum:")
            print(np.sum(matrix, axis=1))

        elif n % 4 == 0:
            matrix = arr.reshape(4, n // 4)
            print(matrix)

            print("\nRow-wise Sum:")
            print(np.sum(matrix, axis=1))

        else:
            print("Array cannot be reshaped into a suitable 2D matrix.")

except ValueError:
    print("Invalid input! Please enter a valid integer.")

except Exception as e:
    print("An error occurred:", e)

finally:
    print("\nProgram Finished.")