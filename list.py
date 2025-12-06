list1=[] #empty list
l1=list()# empty list using constructor

#list with a value
l2=[10,20,30,40,50]
l3=list((10,20,30,40,50))
l4=list(range(0,5))
l5=list("ABC")
print(l5)

#accesing value
print(l2[0])
print(l2[-2])
print(l2)

"""slicing"""
print("slicing")
print(l2[4:3])
print(l2[2:])
print(l2[1:])

print("Deleting a value in a list")
list2=[10,20,30,40]
list2.pop(2)
print(list2)



























3