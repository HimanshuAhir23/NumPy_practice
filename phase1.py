import numpy as np

arr_1d= np.array([1,2,3,4,5,6])
print("1d array: ",arr_1d)

arr_2d=np.array([[1,2,3],[4,5,6]])
print("2d array: ",arr_2d)


#LIST VS NUMPY ARRAY
py_list=[1,2,3,4]
print("lsit multi: " ,py_list * 2)

np_array=np.array([1,2,3,4,5,6])  # element wise multiplication
print("np array multi: ",np_array * 2) # (scalar multiplication)