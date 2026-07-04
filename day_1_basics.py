lst = [1,"jeel",4.5,True] #flexible but slow
#it is slow because it has to check type of each element

import numpy as np
arr = np.array([1,2,3,4]) #fixed type + fast
print(arr)
#Python List = Grocery shop with mixed items
#NumPy Array = Factory line

arr = np.array([[1,2,3,7],
                [4,5,6,8]])
print(arr.ndim) #ndim shows dimension of the array
print(arr.shape) #shape  shows number of rows and columns
print(arr.dtype) #int64 means all elements are integers(data type)
print(arr.itemsize) #how many bytes are used by each elements(memory per element)

