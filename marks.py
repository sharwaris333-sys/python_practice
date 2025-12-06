m1=int(input("enter a marks of asubject-1"))
m2=int(input("enter a marks of subject-2"))
m3=int(input("enter a marks of a subject-3"))
total=m1+m2+m3
per=m1+m2+m3/3

if per>=75:
    print("distinction")
elif per>=60 and per>= 65:
    print("first class")
elif per>=45 and per>=60:
    print("second class")

elif per>=40 and per>=45:
    print("pass")
else:
    print("fail")



