year=int(input("year:"))

if(year%400==0) or (year%4==0 and year%100!=0):
    if 2001<=year<=2100:
        print("21st century leap year")
    else:
        print("leap year")
else:
    print("it is not a leap year")        





               
