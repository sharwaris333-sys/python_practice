# Numpy :- It is a one of the powerfull python library which is used for fast calculation 
#mathematical operation and it works on array and numbers
#in ML it is used for input formating
import numpy as np
arr = np.array([10,20,30,40])
print(arr)
#2D array
arr2 = np.array([[1,2,3],[4,5,6]])
print(arr2)
print(arr.dtype)
print(arr2.ndim)
#basic mathematical operations
a = np.array([10,15,20])
b = np.array([2,3,4])

print(a+b)
print(a-b)
print(a*b)
print(a/b)

#numpy function
print(np.zeros((2,3)))# it will take two input (row,columm) and gives op in zero form
print(np.ones((3,3)))# in will take two input(row,column) and gives op in ones form
print(np.arange(1,10))# it will take two input(start,stop)and gives list as output
print(np.linspace(0,1,5))# this function take three input (start,end,numofvalues)
#which means we have to print numbers between 0 and 1.