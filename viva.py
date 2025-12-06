#list
#creat a list
from pickletools import pystring


My_list = [1,2,3,4,5]
print(min(My_list))
print(max(My_list))

#string

pystring = "Sharwari Naresh Shinde"
seprate = pystring.split()
print(seprate)

#tuple
My_tuple = (10,20,30,40,50)
print(My_tuple)
print(min(My_tuple))
print(max(My_tuple))
print(My_tuple.count(20))
print(My_tuple.index(20))

#set
Set = {1,2,3,4}
print(Set.clear())

#dictionary
dict1 = {'name':'sharu','age':18}
print(dict1)
print(dict1.get('name'))
x=dict1.copy()
print(x)

dict2={1:'Sharu',2:'sanu',3:'riya'}
dict3={4:'priya',5:'samu'}
dict2.update(dict3)
print(dict2)