import math
employee_name = input("Enter employee name: ")
basic_salary = int(input("Enter basic salary: "))
bonus_percentage = float(input("Enter bonus percentage: "))
tax_rate = float(input("Enter tax rate: "))
bonus = basic_salary * bonus_percentage / 100
tax = (basic_salary + bonus) * tax_rate / 100
final_salary = math.ceil(basic_salary + bonus - tax)
print(f"\nEmployee Name: {employee_name}")
print(f"Basic Salary: {basic_salary}")
print(f"Bonus: {bonus}")
print(f"Tax: {tax}")
print(f"Final Salary: {final_salary}")
print(f"Square Root of Bonus: {math.sqrt(bonus):.2f}")
