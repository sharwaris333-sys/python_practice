numbers=[2,3,4,5,10,13,17,18,19]
prime=[]

for num in numbers:
    if num>1:
        for i in range(2,num):
            if num%i==0:
                break
            else:
                prime.append(num)
print("prime number",prime)

