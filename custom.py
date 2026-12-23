class NotEligibleError(Exception):
    pass

class WeakPasswordError(Exception):
    pass

class ProductNotAvailableError(Exception):
    pass

class InsufficientStockError(Exception):
    pass

class InvalidQuantityError(Exception):
    pass

def check_age():
    try:
        age=int(input("Enter your age: "))
        if age<18:
            raise NotEligibleError
        print("You are eligible.")
    except NotEligibleError:
        print("Not eligible! Age must be 18 or above.")
    except ValueError:
        print("Please enter a valid age.")

def check_password():
    password=input("Enter your password: ")
    try:
        if len(password)<8:
            raise WeakPasswordError
        print("Strong password.")
    except WeakPasswordError:
        print("Weak password! Password must contain at least 8 characters.")

def shopping_cart():
    products={"Laptop":5,"Phone":10,"Headphones":0}
    print("Available products:",products)
    try:
        product=input("Enter product name: ")
        if product not in products:
            raise ProductNotAvailableError
        quantity=int(input("Enter quantity: "))
        if quantity<=0:
            raise InvalidQuantityError
        if quantity>products[product]:
            raise InsufficientStockError
        products[product]-=quantity
        print("Product added to cart successfully.")
        print("Remaining stock:",products[product])
    except ProductNotAvailableError:
        print("Product is not available.")
    except InsufficientStockError:
        print("Insufficient stock!")
    except InvalidQuantityError:
        print("Invalid quantity! Enter a positive number.")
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