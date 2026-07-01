import numpy as np
# Generate a 1D array of 20 random integers between 1 and 50
arr = np.random.randint(1, 51, size=20)

# Display the generated array
print("Array:", arr)

# Print the minimum value and its index
print("Minimum value:", arr.min(), "at index:", arr.argmin())

# Print the maximum value and its index
print("Maximum value:", arr.max(), "at index:", arr.argmax())

# Print the sum of all elements
print("Sum of all elements:", arr.sum())

# Print the mean (average) of the array
print("Mean:", arr.mean())

# Print the standard deviation
print("Standard Deviation:", arr.std())