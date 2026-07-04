import numpy as np

arr = np.zeros(5)  #creating an array of zeros
print(arr) #default data type is float
print(arr.dtype) #we can chech the dtype

arr = np.zeros(5,dtype = int) #creating integer zeros
print(arr)

arr = np.zeros((3,4)) #creating a 2D zeros array
print(arr)

arr = np.ones((2,3)) #creating an array of ones
print(arr)

arr = np.ones((2,3),dtype = int) #integer ones
print(arr)

arr = np.full((2,3),7) #creating an array with 7 number
print(arr)

#suppose you're buuilding a game and initially every player's score is 0.
scores = np.zeros(100)

#imagine a classroom where every student gets 5 bonus marks.
bonus = np.full(60,5) #every student starts with 5 marks