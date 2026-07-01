import numpy as np
# Create a 4x5 matrix with random integers from 20 to 80
arr = np.random.randint(20, 81, size=(4, 5))

# Display the matrix
print("Matrix:")
print(arr)

# Print the minimum value
print("Minimum value:", arr.min())

# Print the maximum value
print("Maximum value:", arr.max())

# Print the sum of all elements
print("Sum of all elements:", arr.sum())

# Print the mean (average)
print("Mean:", arr.mean())

# Print the standard deviation
print("Standard Deviation:", arr.std())

# Print the sum of each row
print("Sum of each row:", arr.sum(axis=1))

# Print the sum of each column
print("Sum of each column:", arr.sum(axis=0))