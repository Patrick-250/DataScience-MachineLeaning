import numpy as np

list=[1,2,4,5]

array=np.array(list) #numpy array
# print(array)

list2=[[33,45,5,23,34],[234,4,235,36,364]]
TwoD_array=np.array(list2)
# print(type(TwoD_array))

"""Numpy built in methods to create arrays"""
start=0
stop=10
step=2
np_array=np.arange(start,stop,step) #this makes array of even mnumbers between 0 and 10(excluded)
# print(np_array)
np_defaultstep_array=np.arange(0,10) #step defaults to one
# print(np_defaultstep_array)


zeros_array=np.zeros(4) #makes a numpy array of 4 zeros in 1 dimension.. comes as a float 0.
# print(zeros_array)

# npm.zeros((rows,columns)) specifying dimensions... give them as a tuple

ones_array=np.ones(6)  #makes a numpy array of 6 ones in 1 dimension.. comes as a float 1.
# print(ones_array)

# npm.ones(rows,columns) specifying dimensions
dim_array=np.ones((3,6)) #3 rows, 6 columns of ones
# print(dim_array)

# evenly_spaced_array=np.linspace(start,stop,number_of_points) # create a new array of evenly distributed points between start and stop

evenly_spaced_array=np.linspace(0,30,40)  #40 equal points between zero and 30.. i.e distance between 2 consecutive numbers is always the same
# print(evenly_spaced_array)

"""identity matrix; a matrix where the diagonal is all ones and all other elements are zeros..."""

id_matrix_arr=np.eye(5) # eye() takes one argument for number of rows(same as columns in identity matrix) and makes a diagonal of all ones and other elements zeros...
# print(id_matrix_arr)
identity_matrix_eight_rowsand_columns=np.eye(8)
# print(type(identity_matrix_eight_rowsand_columns))

"""creating array of random numbers"""

#random numbers with equal points distance
np.random.rand(5)
#there is also randn() and randint()

""" some methods"""

arr=np.arange(0,25)
# print(arr)
# print(arr.reshape(5,5))

# print(arr.max())
# print(arr.min())

#indices of min or max

# print(arr.argmax())
# print(arr.argmin())

