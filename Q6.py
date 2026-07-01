import numpy as np
# Create a 5x5 matrix with random integers from 1 to 100
arr = np.random.randint(1, 101, size=(5, 5))

# Display the original matrix
print("Original Array:")
print(arr)

# Print the diagonal elements
print("\nDiagonal Elements:")
print(np.diag(arr))

# Print all elements greater than 50
print("\nElements Greater Than 50:")
print(arr[arr > 50])

# Replace all elements less than 30 with 0
arr[arr < 30] = 0

# Display the modified matrix
print("\nModified Array:")
print(arr)