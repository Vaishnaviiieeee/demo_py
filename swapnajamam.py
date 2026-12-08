# import numpy as np
# # 1.create one diamentional array
# marks = np.array([10,25,56,78,32])
# print(marks)
# # 2.create two diamentional array
marks=np.array([
    [15,43,44,75],
    [56,11,83,90],
    [25,64,13,98],
    [98,75,81,37]
])
# print(marks)

# # 3.understand the properties of an an array
# print(marks.ndim)
# print(marks.shape)
# print(marks.size)
# print(marks.dtype)

# # 4.Array functions
# print(np.zeros(4,4))
# print(np.ones())
# print(np.arange())
# print(np.linspace(0,100,5))

# # 5.Indexing and slicing
# print(marks[0])
# print(marks[:,1])
# print(marks[1,2])
# print(marks[0:2,:])

# # 6.Mathematical operations on array
# print(marks+5)
# print(marks * 2)
# print(marks - 10)
# print(marks/2)

# # 7.Aggregation functions
# print(marks.sum())
# print(marks.mean())
# print(marks.min())
# print(marks.max())

# #8.Axis operation
# print(marks.mean(axis=0))#column
# print(marks.mean(axis=1)) #row



#lowest marks in each subject
# low = marks.min(axis=0)
# print(low)
# #find the total marks obtain by each student
# total_marks = marks.sum(axis=1)
# print("Total marks:", total_marks)

# Add grace marks without allowing any marks to exceed 100

