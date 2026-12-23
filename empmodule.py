
from employee import Employee

n = int(input("Enter number of employees: "))

employees = []

for i in range(n):
    print(f"\nEnter Employee {i+1} Details")

    emp_id = int(input("Enter Employee ID: "))
    name = input("Enter Employee Name: ")
    salary = float(input("Enter Basic Salary: "))

    emp = Employee(emp_id, name, salary)
    employees.append(emp)

print("\n===== Employee Details =====")

for emp in employees:
    print("\nEmployee ID:", emp.emp_id)
    print("Employee Name:", emp.name)
    print("Basic Salary:", emp.basic_salary)
    print("HRA:", emp.calculate_hra())
    print("DA:", emp.calculate_da())
    print("Gross Salary is:", emp.calculate_gross_salary())
