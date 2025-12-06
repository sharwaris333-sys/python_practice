#creating a tuple in python
tuple1=(10,20,30)
tuple2=(10,"ab",23.5,'j')
tuple3=("python",[10,20,30],[11,"abs",23.56])
tuple4=10,20,30,40 #tuple can be created without using paranthesis
print(tuple1)
print(tuple2)
print(tuple3)
print(tuple4)

#Tuple Assignment
#no of variable in tuple at left of assignment must be match to the no of items intuple right of the assignment
vijay= (11,"vijay","Raigad")
(id,name,city)=vijay
print(id)
print(name)

#Swapping the value of two variable using tuple
x=10
y=20
print(x,y)
x,y=y,x
print(x,y)

#Deleting aTuple
#Tuples are immutable we can not chnage it so we can completly removed the tuple instead
#t1=(10,20)
#del t1
#print(t1)

#Deleting a element from a tuple
a=(1,2,3,4)
b= a[:2]+ a[3:]
print(b)

#deleting and updating (both operations are not allowed to be performed on tuple) so we can convert tuple into list
#and covert list back to tupple
tuple0= (1,2,3,4)
list1= list(tuple0)
del list1[2]
b= tuple(list1)
print(b)





