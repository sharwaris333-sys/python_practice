import math
#taking radius and hee=ight as a input from user
radius = float(input("enter a radius:"))
height = float(input("enter a height:"))

#formula for finding a volume and area
volume = math.pi*radius**2*height
area = 2*math.pi*radius*(radius+height)
#printing
print(f"the volume of a surface:{volume:.2f}")
print(f"The area of a cylinder:{area:.2f}")