import numpy as np 

# array_1d = np.array([1,2,3,4,5])
# print(array_1d)

# array_2d = np.array([[1,2,3,4], [6,7,8,9]])
# print(array_2d)

# py_list  = [1,2,3] 
# print(py_list * 2)

# arrayss = np.array([1,2,3]) 
# print(arrayss * 2)


                                # creating arrays from scratch
                                
# zeros = np.zeros((2,4))
# print(zeros)

# ones = np.ones((2,3))
# print(ones)

# specfc = np.full((2,3),7)
# print(specfc)

# Random always lies btwn 0-1 we can multiply as per our required digits 
# randomss = np.random.random((2,2))
# print(randomss)

# sequencess  = np.arange(0,8,2)
# print(sequencess)


                    # Vector
# vecotrss = np.array([1,2,3,4])
# print("vecotrss",vecotrss)

#                     # Matrix
# Matrixxx = np.array([[1,2,3,4], [5,6,7,8]])
# print("Matrix", Matrixxx)

#                     # Matrix
# tensors  = np.array([[[1,2], [3,4]],
#                     [[5,6],[7,8]]])
# print("Tensor", tensors)
# print(tensors.ndim)

                    # Array Proppoerties 

# arr = np.array([[1,2,3], [4,5,6]])
# print(arr.shape)
# print(arr.ndim)
# print(arr.size)
# print(arr.dtype)

# arr = np.arange(12)
# print(arr)

# reshapess = arr.reshape(4,3)
# print("\n", reshapess)

# flattn = reshapess.flatten()
# print("flatten", flattn)
# # It returns the copy array 

# raveled = reshapess.ravel()
# print("raveled", raveled)
# It returns the orginal array 

# Transpose 2*3  3*2
# transposed = reshapess.T
# print(transposed)