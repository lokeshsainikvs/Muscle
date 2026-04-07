# ------------------- Step 1: Importing Libraries -------------------
import numpy as np
import matplotlib.pyplot as plt

# ------------------- Step 2: Creating Arrays -------------------

# 1D, 2D, and 3D arrays
arr1 = np.array([1, 2, 3, 4, 5])
arr2 = np.array([[1, 2, 3], [4, 5, 6]])
arr3 = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])

# Printing arrays
print("\n1D Array:", arr1)
print("\n2D Array:\n", arr2)
print("\n3D Array:\n", arr3)

# Special arrays
zeros = np.zeros((3, 3))
ones = np.ones((2, 2))
empty = np.empty((2, 2))  # Uninitialized values
full = np.full((2, 2), 7)  # Filled with 7s
print("\nZeros Array:\n", zeros)
print("\nOnes Array:\n", ones)
print("\nEmpty Array (Uninitialized):\n", empty)
print("\nFull Array with 7s:\n", full)

# Range and evenly spaced values
range_arr = np.arange(0, 50, 5)  # Start, stop, step
linspace_arr = np.linspace(0, 1, 10)  # Evenly spaced
print("\nRange Array:\n", range_arr)
print("\nLinspace Array:\n", linspace_arr)

# Identity matrix and diagonal matrix
identity = np.eye(4)
diag = np.diag([10, 20, 30])
print("\nIdentity Matrix:\n", identity)
print("\nDiagonal Matrix:\n", diag)

# ------------------- Step 3: Array Operations -------------------

# Arithmetic operations
arr = np.array([10, 20, 30, 40])
print("\nOriginal Array:", arr)

print("\nAddition:", arr + 5)
print("Subtraction:", arr - 5)
print("Multiplication:", arr * 2)
print("Division:", arr / 2)
print("Modulo:", arr % 7)
print("Exponentiation:", arr ** 2)

# Element-wise operations
print("\nElement-wise square root:", np.sqrt(arr))
print("Element-wise exponential:", np.exp(arr))
print("Element-wise logarithm:", np.log(arr))

# ------------------- Step 4: Indexing & Slicing -------------------

# Accessing individual elements
print("\nElement at index 2:", arr[2])
print("Last element:", arr[-1])

# Slicing
print("\nSlicing (1:3):", arr[1:3])
print("Every second element:", arr[::2])

# 2D slicing
print("\nFirst row:", arr2[0, :])
print("Second column:", arr2[:, 1])

# Fancy indexing
fancy_indices = np.array([0, 2])
print("\nFancy Indexing (0,2):", arr[fancy_indices])

# ------------------- Step 5: Shape & Reshape -------------------

# Shape and size
print("\nShape of arr2:", arr2.shape)
print("Size of arr2:", arr2.size)

# Reshaping
reshaped = np.arange(16).reshape(4, 4)
print("\nReshaped Array (4x4):\n", reshaped)

# Flattening
flat = reshaped.flatten()
print("\nFlattened Array:", flat)

# Expanding dimensions
expanded = np.expand_dims(arr1, axis=0)
print("\nExpanded Dimension:", expanded)

# ------------------- Step 6: Concatenation & Stacking -------------------

# Concatenating arrays
arr_a = np.array([[1, 2], [3, 4]])
arr_b = np.array([[5, 6], [7, 8]])

# Horizontal and vertical stacking
h_stack = np.hstack((arr_a, arr_b))
v_stack = np.vstack((arr_a, arr_b))

print("\nHorizontal Stack:\n", h_stack)
print("\nVertical Stack:\n", v_stack)

# Depth stacking
d_stack = np.dstack((arr_a, arr_b))
print("\nDepth Stack:\n", d_stack)

# ------------------- Step 7: Filtering & Boolean Indexing -------------------

# Boolean indexing
bool_filter = arr > 20
print("\nFiltered Array (greater than 20):", arr[bool_filter])

# Masking
masked = np.ma.masked_greater(arr, 25)
print("\nMasked Array (>25 hidden):", masked)

# ------------------- Step 8: Mathematical Operations -------------------

# Aggregate functions
data = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9])

print("\nMean:", np.mean(data))
print("Median:", np.median(data))
print("Standard Deviation:", np.std(data))
print("Variance:", np.var(data))

# Sum, min, max
print("\nSum:", np.sum(data))
print("Min:", np.min(data))
print("Max:", np.max(data))

# Cumulative sum and product
print("\nCumulative Sum:", np.cumsum(data))
print("Cumulative Product:", np.cumprod(data))

# ------------------- Step 9: Random Module -------------------

# Random integers
rand_ints = np.random.randint(1, 100, size=(3, 3))
print("\nRandom Integers:\n", rand_ints)

# Random normal distribution
rand_norm = np.random.normal(0, 1, 10)
print("\nRandom Normal Distribution:\n", rand_norm)

# Random choice
choices = np.random.choice(['A', 'B', 'C', 'D'], size=5)
print("\nRandom Choices:\n", choices)

# ------------------- Step 10: Linear Algebra -------------------

# Dot product
mat1 = np.array([[1, 2], [3, 4]])
mat2 = np.array([[5, 6], [7, 8]])
dot_product = np.dot(mat1, mat2)
print("\nDot Product:\n", dot_product)

# Matrix multiplication
mat_mult = np.matmul(mat1, mat2)
print("\nMatrix Multiplication:\n", mat_mult)

# Determinant
det = np.linalg.det(mat1)
print("\nDeterminant of mat1:", det)

# Inverse
inverse = np.linalg.inv(mat2)
print("\nInverse of mat2:\n", inverse)

# Eigenvalues and eigenvectors
eig_vals, eig_vecs = np.linalg.eig(mat1)
print("\nEigenvalues:", eig_vals)
print("Eigenvectors:\n", eig_vecs)

# ------------------- Step 11: Saving & Loading Data -------------------

# Saving and loading
np.save('my_array.npy', arr)
loaded_arr = np.load('my_array.npy')
print("\nLoaded Array:", loaded_arr)

# ------------------- Step 12: Plotting & Visualization -------------------

# Histogram
incomes = np.random.normal(50000, 10000, 1000)
plt.hist(incomes, bins=20)
plt.title("Income Distribution")
plt.xlabel("Income")
plt.ylabel("Frequency")
plt.show()

# Line plot
x = np.arange(0, 10, 0.1)
y = np.sin(x)
plt.plot(x, y, label='Sine Wave')
plt.title("Sine Wave")
plt.xlabel("X")
plt.ylabel("Y")
plt.legend()
plt.show()

# ------------------- Step 13: Handling NaN and Infinity -------------------

x = np.array([1, 2, np.nan, np.inf, 5])

# Check for NaN and Infinity
print("\nIs NaN:", np.isnan(x))
print("Is Infinite:", np.isinf(x))

# Replace NaN and Inf with -1
x[np.isnan(x) | np.isinf(x)] = -1
print("\nReplaced Array:", x)

# ------------------- Step 14: NumPy Version -------------------
print("\nNumPy Version:", np.__version__)

