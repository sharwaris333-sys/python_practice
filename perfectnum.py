#program to find a perfect number
#perfect number means the sum of diviors is equal to the number
#example 6->1,2,3 are divisors and (1+2+3)=6 so they are divisor

n=int(input("enter a number:"))
sum=0
for i in range(1,n):
    if n%i==0:
        sum=sum+i
if sum==n:
    print(n,"it is a perfect number")
else:
    print(n,"ti is not a perfect number")



    