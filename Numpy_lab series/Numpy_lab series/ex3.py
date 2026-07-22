# print the array related attributes

import numpy as np 

# create the 4 X 2 array of data type as unsigned int16  ( unsigned - no negetive numbers)
# int16    --> integer with memory 2 bytes
# we use np.array() method and dtype

my_array=np.array([[1,2],[3,4],[5,6],[7,8]],dtype=np.uint16)

# print the attributes of array
print("The shape of an array :",my_array.shape)
print("The number of dimensions of array :",my_array.ndim)
print("The size of each element in bytes :",my_array.itemsize)

# explaination np.array() method converts the python list into numpy array and
# provides efficient mathematical operations

