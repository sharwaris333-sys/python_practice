#taking a input from a user
number= int(input("Enter the number:"))
#intialize the  factorial variable
fact=1
#loop to calculate factorial
for i in range(1,number+1):
    fact*=i #multiplying fact with i

#Displaying the result
print("factorial of",number,"is",fact)
    