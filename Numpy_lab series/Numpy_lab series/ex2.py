# convert 1D array to 2D arrays with 2 rows

import numpy as np 

arr=np.arange(6)
arr_2d=arr.reshape(2,3)
print(arr)
print(arr_2d)

# reshape(2,3) gives new shape to the existing array without changing the data
# we specify new shape as tuple (rows,columns)