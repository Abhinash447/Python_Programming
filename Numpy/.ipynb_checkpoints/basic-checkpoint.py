# # Python lise (slow)
# # a = [1,2,3,4]
# # b = [x*2 for x in a]

# # print(a);
# # print(b);

# # # numpy (fast)
# import numpy as np
# a = np.array([1,2,3,4])
# # b = a*2
# # print(a)
# # print(b)

# # Zeros 
# z = np.zeros((3, 3))  # 3x3 => 2D Matrix
# # print(z)

# # Ones 
# o = np.ones((2,3))  # 2x3 => 2D matrix
# # print(o);

# # Range
# r = np.arange(0, 10, 2)
# # print(r);

# # Even spacing
# # l = np.linspace(0, 1, 5)
# # print(l)

# # a = np.array([[1,2,3],[4,5,6],[2,3,5]])

# # print(a.shape)  # gives shape of matrix => data pipeline structure
# # print(a.ndim)   # give dimention of matrix
# # print(a.dtype)  # datatype
# # print(a.size)   # size of matrix

# # Indexing & Slicing 
# # a = np.array([10,20,30,40])

# # print(a[0])  
# # print(a[-1]) 
# # print(a[1:3])  #first will include 2nd will not

# # a = np.array([[1,2,3],[4,5,6]])

# # print(a[0,1])  # 0 = row and 1 = column
# # print(a[:,0])  # : => row, 0 => 0th coloum all value
# # print(a[1,:]) # 1 => 1st all valuse

# # a = np.array([1,2,3])
# # b = a[0:2]  # Range between 

# # print(b)

# # b[0] = 100
# # print(a)  # [100,2,3] Slicing gives VIEW, not copy

# #################################################
# ## arithmetic operations on array
# # a = np.array([1,2,3])
# # b = np.array([4,5,6])

# # print(a + b)  # add the both arrays values
# # print(a * b)  # multiply the both arrays values
# # print(a / b)

# # a = np.array([1,2,3])
# # b = 10

# # print(a + b)

# # Avoid this
# # for i in range(len(a)):
# #     a[i] += 10

# # print(a) # [11, 12, 13]

# # a += 10
# # print(a)  # Faster

# ################################
# # Why NumPy is fast
# # Stores data in contiguous blocks
# # No pointer overhead like Python lists

# import sys

# # NumPy uses less memory + faster computation
# # a = list(range(10000))
# # b = np.arange(1000)

# # print(sys.getsizeof(a))
# # print(b.nbytes)

# ###################################
# # Transform large arrays
# # Data Cleaning
# # Using Python list (slower approach)
# # a = [1, 2, 5, 7, 10, 20, 25, 24]

# # b = list()
# # # Iterate through each element and filter values > 10
# # for i in range(len(a)) :
# #     if a[i] > 10 :
# #         b.append(a[i])  # Fixed: append() is a method, not assignment
# # print("Filtered list:", b)  # Output: [20, 25, 24]

# # Using NumPy array (faster approach)
# # a = np.array([1, 2, 5, 7, 10, 20, 25, 24])
# # Boolean indexing filters values > 10 in one operation
# # b = a[a > 10]  # Creates array with values greater than 10
# # print("NumPy filtered:", b)  # Output: [20 25 24]

# # data = np.arange(1000000).reshape(1000, 1000)
# # print(data)




# Fast computation – Performs numerical operations much faster than normal Python lists.
# Array handling – Used to create and work with multi-dimensional arrays (1D, 2D, 3D, etc.).
# Mathematical operations – Supports addition, subtraction, multiplication, division on whole arrays without loops.
# Efficient memory use – Uses less memory compared to Python lists for large data.
# Linear algebra support – Helps in matrix multiplication, dot products, inverse, etc.