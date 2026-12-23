class NotEligibleError(Exception):
    def __init__(self,message):
        super().__init__(message)

class WeakPasswordError(Exception):
    def __init__(self,message):
        super().__init__(message)

class ProductNotAvailableError(Exception):
    def __init__(self,message):
        super().__init__(message)

class InsufficientStockError(Exception):
    def __init__(self,message):
        super().__init__(message)

class InvalidQuantityError(Exception):
    def __init__(self,message):
        super().__init__(message)

def check_age():
    try:
        age=int(input("Enter your age: "))
        if age<18:
            raise NotEligibleError("Age must be 18 or above.")
        print("You are eligible.")
    except NotEligibleError as e:
        print(e)
    except ValueError:
        print("Please enter a valid age.")

def check_password():
    try:
        password=input("Enter your password: ")
        if len(password)<8:
            raise WeakPasswordError("Password must contain at least 8 characters.")
        print("Strong password.")
    except WeakPasswordError as e:
        print(e)

def shopping_cart():
    products={"Laptop":5,"Phone":10,"Headphones":0}
    print("Available products:",products)
    try:
        product=input("Enter product name: ")
        if product not in products:
            raise ProductNotAvailableError("Product is not available.")
        quantity=int(input("Enter quantity: "))
        if quantity<=0:
            raise InvalidQuantityError("Enter a positive quantity.")
        if quantity>products[product]:
            raise InsufficientStockError("Insufficient stock!")
        products[product]-=quantity
        print("Product added to cart successfully.")
        print("Remaining stock:",products[product])
    except ProductNotAvailableError as e:
        print(e)
    except InsufficientStockError as e:
        print(e)
    except InvalidQuantityError as e:
        print(e)
    except ValueError:
        print("Please enter a valid quantity.")

def menu():
    while True:
        print("\n1. Check age eligibility")
        print("2. Check password strength")
        print("3. Shopping cart")
        print("4. Exit")
        choice=input("Enter your choice: ")
        if choice=="1":
            check_age()
        elif choice=="2":
            check_password()
        elif choice=="3":
            shopping_cart()
        elif choice=="4":
            print("Exiting program...")
            break
        else:
            print("Invalid choice!")

menu()