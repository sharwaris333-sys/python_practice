#Arithmetic Operators
print("Arithmetic operation")
a = int(input("Enter a num1:"))
b = int(input("Enter a num2:"))
print("Addition:",a+b)
print("Substraction:",a-b)
print("Multiplication:",a*b)
print("Division:",a/b)
print("expoentation:",a**b)
print("floor division:",a//b)
print("/n")

#Relational operation
print("Relational Operation")
x = int(input("Enter a x:"))
y = int(input("enter a y:"))
print("x==y:",x==y)
print("x!=y:",x!=y)
print("x<y:",x<y)
print("x>y:",x>y)
print("x>=y:",x>=y)
print("x<=y:",x<=y)
print("/n")
#logical operator
print("logical operator:")
a= True
b= False
print("a and b",a and b)
print("a or b",a or b)
print("not a:",not a)
print("/n")

#Assignment Operator
print("Assignment Operator:")
num1 = int(input("enter a value of a="))
num1+=5
print("a+=5",num1)
num1-=5
print("a-=5",num1)
num1*=5
print("a*=5",num1)
num1/=5
print("a/=5",num1)
num1%5
print("a%=5",num1)
print("/n")

#bitwise operator
print("Bitwise Operator:")
a= int(input("Enter a="))
b = int(input("Enter a b="))
print("a&b:",a&b)#bitwise AND
print("a|b:",a|b)#bitwise OR
print("a^b:",a^b)#bitwise XOR
print("~a:",~a)#bitwise NOT
print("a<<b:",a<<b)#bitwise left shift
print("a>>b:",a>>b)#bitwise Right shift
print("/n")

#Membership operator
print("Membership Operator:")
number = [1,2,3,4,5]
print(number)
print("3 in number:",3 in number)
print("7 not in number:",7 not in number)
print("/n")

#Identity Operator
print("Identity Operator:")
x=[1,2,3]
z=x
print(z)
print(x)
y=[1,2,3]
print(y)
print("x is y:",x is y)
print("x is not :",x is not z)