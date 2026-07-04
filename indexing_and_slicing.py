#Indexing means accessing a specific element in an array using its position
#Slicing means accessing multiple consecutive elements instead of just one.

import numpy as np

arr = np.array([10,20,30,40,50])

print(arr)
print(arr[0]) #accesss one element
print(arr[-1]) #negative indexing
print(arr[-2])

#slicing(general syntax)
#array[start:stop:step] #but stop index is not included
#step shows how many positions to jump

print(arr[1:4])
print(arr[:3]) #no starting index means start from beginning
print(arr[2:]) #no ending index means go till the end
print(arr[:]) #entire array
print(arr[::2]) #it jumps every 2 elements
print(arr[::-1]) #reverse an array

#2D ARRAYS

arr = np.array([[1,2,3,],
                [4,5,6,],
                [7,8,9]])
print(arr)
print(arr[0,1]) #access one element
print(arr[2,2])
print(arr[1]) #access complete row
print(arr[:,1]) #access complete column
print(arr[0:2]) #row slicing
print(arr[:,0:2]) #column slicing

arr[1,2] = 100 #modify elements directly
print(arr)

arr[:,1] = 50 #change an entire column
print(arr)

marks = np.array2string([[90,85,88],
                         [78,80,86],
                         [95,91,93]])

print(marks[:,1])