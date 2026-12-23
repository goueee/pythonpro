def integer_input():
    try:
        num=int(input("Enter an integer: "))
        print("Entered number:",num)
    except ValueError:
        print("Invalid input! Please enter an integer.")

def list_index():
    numbers=[10,20,30,40,50]
    print("List:",numbers)
    try:
        index=int(input("Enter an index: "))
        print("Element:",numbers[index])
    except ValueError:
        print("Invalid input! Enter a number.")
    except IndexError:
        print("Invalid index!")

def division():
    try:
        num1=float(input("Enter first number: "))
        num2=float(input("Enter second number: "))
        result=num1/num2
        print("Result:",result)
    except ValueError:
        print("Invalid input! Please enter numbers.")
    except ZeroDivisionError:
        print("Cannot divide by zero.")

def division_else_finally():
    try:
        num1=float(input("Enter first number: "))
        num2=float(input("Enter second number: "))
        result=num1/num2
    except ValueError:
        print("Invalid input! Please enter numbers.")
    except ZeroDivisionError:
        print("Cannot divide by zero.")
    else:
        print("Result:",result)
    finally:
        print("Program execution completed")

def menu():
    while True:
        print("\n1. Accept an integer")
        print("2. Access list element")
        print("3. Division with exception handling")
        print("4. Division using try, except, else and finally")
        print("5. Exit")
        choice=input("Enter your choice: ")
        if choice=="1":
            integer_input()
        elif choice=="2":
            list_index()
        elif choice=="3":
            division()
        elif choice=="4":
            division_else_finally()
        elif choice=="5":
            print("Exiting program...")
            break
        else:
            print("Invalid choice! Please try again.")

menu()