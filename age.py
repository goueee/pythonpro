
import string


def turn_100():
    name = input("Enter your name: ")
    age = int(input("Enter your age: "))

    current_year = 2026
    year = current_year + (100 - age)

    print(name, "will turn 100 years old in", year)


def sum_odd():
    total = 0

    for i in range(1, 51):
        if i % 2 != 0:
            total += i

    print("Sum of odd numbers:", total)


def sandwich_price():
    print("Sandwich Menu")
    print("Chicken - Rs.100")
    print("Veg - Rs.60")
    print("Cheese - Rs.80")

    choice = input("Enter your sandwich choice: ").strip().lower()

    if choice == "chicken":
        print("Price: Rs.100")
    elif choice == "veg":
        print("Price: Rs.60")
    elif choice == "cheese":
        print("Price: Rs.80")
    else:
        print("Item not available in the menu")


def search_element():
    arr = [10, 20, 30, 40, 50]

    num = int(input("Enter the element to search: "))

    if num in arr:
        index = arr.index(num)
        print("Element found in the position", index)
    else:
        print("Element not found")


def find_average():
    n = int(input("Enter the number of integers: "))

    total = 0

    for i in range(n):
        num = int(input("Enter a number: "))
        total += num

    if n > 0:
        average = total / n
        print("Average =", average)
    else:
        print("Enter at least one integer")


def check_multiple():
    num = int(input("Enter an integer: "))

    if num % 5 == 0 and num % 7 == 0:
        print(num, "is a multiple of both 5 and 7")
    else:
        print(num, "is not a multiple of both 5 and 7")


def prime_numbers():
    print("Prime numbers between 100 and 200:")

    for num in range(100, 201):
        is_prime = True

        for i in range(2, num):
            if num % i == 0:
                is_prime = False
                break

        if is_prime:
            print(num, end=" ")

    print()


def count_digit_five():
    count = 0

    for num in range(1, 1001):
        if '5' in str(num):
            count += 1

    print("Numbers containing digit 5:", count)


def electricity_bill():
    units = int(input("Enter electricity units consumed: "))

    if units < 0:
        print("Invalid units")
        return

    if units <= 100:
        bill = units * 1.5
    elif units <= 200:
        bill = (100 * 1.5) + ((units - 100) * 2.5)
    elif units <= 500:
        bill = (100 * 1.5) + (100 * 2.5) + ((units - 200) * 4)
    else:
        bill = (100 * 1.5) + (100 * 2.5) + (300 * 4) + ((units - 500) * 6)

    print("Electricity bill = Rs.", bill)


def login_validation():
    correct_username = "admin"
    correct_password = "12345"

    account_locked = False
    password_expired = False

    username = input("Enter username: ")
    password = input("Enter password: ")

    if account_locked:
        print("Account is locked")
    elif password_expired:
        print("Password has expired")
    elif username != correct_username:
        print("Username does not exist")
    elif password != correct_password:
        print("Incorrect password")
    else:
        print("Login successful")


def banking_menu():
    balance = 1000
    transactions = []

    while True:
        print("\n----- BANKING MENU -----")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Balance")
        print("4. Mini Statement")
        print("5. Exit")

        choice = int(input("Enter your choice: "))

        match choice:
            case 1:
                amount = float(input("Enter deposit amount: "))

                if amount > 0:
                    balance += amount
                    transactions.append("Deposited Rs. " + str(amount))
                    print("Amount deposited successfully")
                else:
                    print("Invalid amount")

            case 2:
                amount = float(input("Enter withdrawal amount: "))

                if amount <= 0:
                    print("Invalid amount")
                elif amount <= balance:
                    balance -= amount
                    transactions.append("Withdrawn Rs. " + str(amount))
                    print("Withdrawal successful")
                else:
                    print("Insufficient balance")

            case 3:
                print("Current balance: Rs.", balance)

            case 4:
                print("\nMini Statement:")

                if len(transactions) == 0:
                    print("No transactions available")
                else:
                    for transaction in transactions:
                        print(transaction)

            case 5:
                print("Thank you for using our banking service")
                break

            case _:
                print("Invalid choice")


def railway_reservation():
    available_seats = 5
    tickets = []
    ticket_id = 1

    while True:
        print("\n----- RAILWAY RESERVATION -----")
        print("1. Book Ticket")
        print("2. Cancel Ticket")
        print("3. Check Availability")
        print("4. Print Ticket")
        print("5. Exit")

        choice = int(input("Enter your choice: "))

        match choice:
            case 1:
                if available_seats > 0:
                    name = input("Enter passenger name: ")
                    age = int(input("Enter passenger age: "))

                    if name.strip() == "" or age <= 0:
                        print("Invalid passenger details")
                    else:
                        ticket = {
                            "id": ticket_id,
                            "name": name,
                            "age": age
                        }

                        tickets.append(ticket)
                        available_seats -= 1

                        print("Ticket booked successfully")
                        print("Your Ticket ID:", ticket_id)

                        ticket_id += 1
                else:
                    print("No seats available")

            case 2:
                cancel_id = int(input("Enter ticket ID to cancel: "))
                found = False

                for ticket in tickets:
                    if ticket["id"] == cancel_id:
                        tickets.remove(ticket)
                        available_seats += 1
                        found = True
                        print("Ticket cancelled successfully")
                        break

                if not found:
                    print("Ticket not found")

            case 3:
                print("Available seats:", available_seats)

            case 4:
                print("\nBooked Tickets:")

                if len(tickets) == 0:
                    print("No tickets booked")
                else:
                    for ticket in tickets:
                        print("------------------")
                        print("Ticket ID:", ticket["id"])
                        print("Passenger:", ticket["name"])
                        print("Age:", ticket["age"])
                        print("------------------")

            case 5:
                print("Exiting railway reservation system")
                break

            case _:
                print("Invalid choice")


def find_occurrences():
    text = input("Enter a string: ")
    substring = input("Enter substring to search: ")

    text_lower = text.lower()
    sub_lower = substring.lower()

    if sub_lower == "":
        print("Substring cannot be empty")
        return

    positions = []
    start = 0

    while True:
        position = text_lower.find(sub_lower, start)

        if position == -1:
            break

        positions.append(position)
        start = position + 1

    if positions:
        print("Substring found at positions:", positions)
        print("Total occurrences:", len(positions))
    else:
        print("Substring not found")


def last_position():
    text = input("Enter a string: ")
    substring = input("Enter substring: ")

    if substring == "":
        print("Substring cannot be empty")
        return

    position = text.rfind(substring)

    if position != -1:
        print("Last position:", position)
    else:
        print("Substring not found")


def remove_non_digits():
    text = input("Enter a string: ")

    result = ""

    for char in text:
        if char.isdigit():
            result += char

    print("String containing only digits:", result)


def remove_empty_strings():
    strings = ["Python", "", "Java", "", "C++", "", "HTML"]

    result = []

    for item in strings:
        if item.strip() != "":
            result.append(item)

    print("Original list:", strings)
    print("List after removing empty strings:", result)


def replace_punctuation():
    text = input("Enter a string: ")

    result = ""

    for char in text:
        if char in string.punctuation:
            result += "#"
        else:
            result += char

    print("Modified string:", result)


def reverse_string():
    text = input("Enter a string: ")

    reversed_text = text[::-1]

    print("Reversed string:", reversed_text)


def sort_strings():
    str1 = input("Enter first string: ")
    str2 = input("Enter second string: ")
    str3 = input("Enter third string: ")

    strings = [str1, str2, str3]
    strings.sort(key=str.lower)

    print("Strings in alphabetical order:")

    for item in strings:
        print(item)


def main():
    while True:
        print("\n========== PYTHON ASSIGNMENT ==========")

        print("\nPREVIOUS PYTHON PROGRAMS")
        print("1. Find year when you turn 100")
        print("2. Sum of odd numbers")
        print("3. Sandwich price")
        print("4. Search an element")
        print("5. Find average")
        print("6. Check multiple of 5 and 7")

        print("\nCONTROL STATEMENT ASSIGNMENT")
        print("7. Prime numbers between 100 and 200")
        print("8. Count numbers containing digit 5")
        print("9. Electricity bill")
        print("10. Login validation")
        print("11. Banking menu")
        print("12. Railway reservation")

        print("\nSTRING ASSIGNMENT")
        print("13. Find all substring occurrences")
        print("14. Find last position of substring")
        print("15. Remove all characters except digits")
        print("16. Remove empty strings from list")
        print("17. Replace punctuation with #")
        print("18. Reverse a string")
        print("19. Sort three strings alphabetically")

        print("0. Exit")

        choice = int(input("\nEnter your choice: "))

        if choice == 1:
            turn_100()
        elif choice == 2:
            sum_odd()
        elif choice == 3:
            sandwich_price()
        elif choice == 4:
            search_element()
        elif choice == 5:
            find_average()
        elif choice == 6:
            check_multiple()
        elif choice == 7:
            prime_numbers()
        elif choice == 8:
            count_digit_five()
        elif choice == 9:
            electricity_bill()
        elif choice == 10:
            login_validation()
        elif choice == 11:
            banking_menu()
        elif choice == 12:
            railway_reservation()
        elif choice == 13:
            find_occurrences()
        elif choice == 14:
            last_position()
        elif choice == 15:
            remove_non_digits()
        elif choice == 16:
            remove_empty_strings()
        elif choice == 17:
            replace_punctuation()
        elif choice == 18:
            reverse_string()
        elif choice == 19:
            sort_strings()
        elif choice == 0:
            print("Program terminated")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
