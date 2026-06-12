# checking the shape of numpy array

import numpy as np
first=np.array([100,200,300,400,500,600])
print(first)
print(first.shape)		# Shape is a Property of first array

print("let's check with double dimension array")
second=np.array([[10,20,30],[40,50,60]])
print(second)
print(second.shape)

print("Let's convert one-d array's shapes")
first.shape=(2,3)		# Here shape is a property but reshape() is a fuction
print(first)
print("Let's convert two-d array's shape")
second.shape=(3,2)
print(second)
print(second.ndim)
