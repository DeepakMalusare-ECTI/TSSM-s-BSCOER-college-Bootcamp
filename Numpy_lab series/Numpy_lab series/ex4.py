# create 3 X 3 numpy array with all values as True (boolean data)

import numpy as np 

arr=np.ones((3,3),dtype=bool)
print(arr)

arr1=np.full((5,5),dtype=bool,fill_value=True)
print(arr1)

arr2=np.zeros((3,4),dtype=bool)
print(arr2)

# single dimension
arr3=np.ones(10)
print(arr3)

arr4=np.zeros(5)
print(arr4)

