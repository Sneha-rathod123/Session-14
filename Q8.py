import numpy as np

# Create the first 3x3 matrix
A = np.array([[1, 2, 3],
              [4, 5, 6],
              [7, 8, 9]])

# Create the second 3x3 matrix
B = np.array([[9, 8, 7],
              [6, 5, 4],
              [3, 2, 1]])

# Display both matrices
print("Matrix A:")
print(A)

print("\nMatrix B:")
print(B)

# Element-wise multiplication
# Each element of A is multiplied by the corresponding element of B.
print("\nElement-wise Multiplication:")
print(A * B)

# Matrix multiplication
# Rows of A are multiplied by columns of B.
print("\nMatrix Multiplication:")
print(A @ B)       

# Element-wise multiplication (*):
# Multiplies corresponding elements of the two matrices.

# Matrix multiplication (@ or np.dot()):
# Multiplies rows of the first matrix with columns of the second matrix.
# This follows the rules of matrix multiplication.