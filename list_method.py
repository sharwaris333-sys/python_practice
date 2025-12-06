#list methods are as follow
#Append() :- this method is used to add item in list at the end.
l1=[10,20,30,40] 
l1.append(50)
print(l1)

#count():- this method return the number of items occurs in a list.
l2=[1,5,5,6]
count_list=l2.count(5)
print(count_list)

#extend():- this method used for to add a element of a sequence at the end of a list
l3=["s","h","a","r","u"]
l4=[1,2,3,4]
l3.extend(l4)
print(l3)

# index():- this method used for to return the index of an item in a list,
#if thier was same number in list then it will return the smallest index in list
list1=[1,2,3,4,5]
print(list1.index(5))

#insert():- it take two parameter on is index and second is number which is going to be insert in list
list1.insert(2,8)
print(list1)

#pop():- this method is used to delete a element and return alast element from a list
list2=[1,2,3,8,9]
print(list2.pop())#it delete and return the last element of an list
print(list2.pop(2))# it delete and return element that is an nth number of index in alist
print(list2.pop(-2))

#remove():- this method is used to remove a item from a list
# is same item is present then it remove small inex item from list
print("remove")
list1.remove(2) 
print(list1)

#reversed():- this method is used to reversed the list
print("reversed")
list1.reverse()
print(list1)

#sort():- this method is used to sort the list items by default its a accending order
print("sorting")
l4=[2,1,5,4,3]
l4.sort()
print(l4)


