#writa a program that takes the length of three side rectangle and determine the type ofrectangle
a=int(input("enter a first side:"))
b=int(input("enter a seconf side:"))
c=int(input("enter a Third side:"))

if a+b>c and a+c>b and b+c>a:
    if a==b==c:
        print("equilateral triangle")
    elif a==b or b==c or a==c:
        print("isoscales triangle")
    else:
        print("scalene triangle")
else:
    print("not a triangle")                