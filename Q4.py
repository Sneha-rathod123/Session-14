import numpy as np
# Create a 1D array containing numbers from 1 to 24
arr1 = np.arange(1, 25)

# Display the original array
print("Original 1D Array:")
print(arr1)
print("Shape:", arr1.shape)

# Reshape into (4, 6)
arr2 = arr1.reshape(4, 6)
print("\nArray reshaped to (4, 6):")
print(arr2)
print("Shape:", arr2.shape)

# Reshape into (3, 8)
arr3 = arr1.reshape(3, 8)
print("\nArray reshaped to (3, 8):")
print(arr3)
print("Shape:", arr3.shape)

# Reshape into (2, 3, 4)
arr4 = arr1.reshape(2, 3, 4)
print("\nArray reshaped to (2, 3, 4):")
print(arr4)
print("Shape:", arr4.shape)