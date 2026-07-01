import numpy as np
# Generate a 6x6 matrix of random numbers
matrix = np.random.randn(6, 6)

# Display the original matrix
print("Original Matrix:")
print(matrix)

# Print the shape, size, and data type
print("\nShape:", matrix.shape)
print("Size:", matrix.size)
print("Data type:", matrix.dtype)

# Find the index of the maximum value
max_index = np.unravel_index(np.argmax(matrix), matrix.shape)
print("\nIndex of maximum value:", max_index)

# Find the index of the minimum value
min_index = np.unravel_index(np.argmin(matrix), matrix.shape)
print("Index of minimum value:", min_index)

# Extract the top-left 3x3 submatrix
print("\nTop-left 3x3 Submatrix:")
print(matrix[:3, :3])

# Replace negative numbers with their absolute values
modified_matrix = np.abs(matrix)

# Display the modified matrix
print("\nModified Matrix:")
print(modified_matrix)

# Print the mean of the modified matrix
print("\nMean of the modified matrix:", modified_matrix.mean())