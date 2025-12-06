#employee Bonus Calculation
#if the employee has more than 10 yers of experience,they recivea 20% on a salary
#if the employee have the 5 and 10 years of experience,they will recive a 10% on a salary 
#if the employee have less than 5 years of experience, they will recive a 5%of bouns on the salary
#if the employee's performance rating below 3(on scale of 1 to 5)they are not eligible for bonus

salary= int(input("Enter salary:"))
experience= int(input("Enter years of experince:"))
performance= float(input("Enter the performance Rating(1 to 5):"))

if performance<3:
    bouns = 0


elif experience>10:
    bouns = salary*0.20
elif experience>=5:
    bouns=salary*0.10
else:
    bouns= salary*0.05

final_salary= salary+bouns
print("Bouns:",bouns)
print("Final Salary:",final_salary)               










