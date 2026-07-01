
import numpy as np
# Create a 2D array of shape (5, 6) with random integers from 10 to 100
arr = np.random.randint(10, 101, size=(5, 6))

# Display the generated array
print("Array:")
print(arr)

# Print the shape of the array
print("Shape of the array:", arr.shape)

# Print the total number of elements
print("Total number of elements (size):", arr.size)

# Print the data type of the array
print("Data type (dtype):", arr.dtype)