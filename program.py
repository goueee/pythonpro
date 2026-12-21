
def list1():
    a = [10, 20, 30, 40]
    b = [50, 60, 70, 80]
    for x, y in zip(a, b):
        print(x, y)

def list2():
    languages = ['Java', 'Python', 'JavaScript']
    languages[1] = '.Net'
    print(languages)

def list3():
    numbers = [10, 20, 10, 30, 10, 40]
    numbers = [x for x in numbers if x != 10]
    print(numbers)

def list4():
    L = ['a', ['bb', 'cc'], 'd']
    L[1].insert(0, 'dd')
    print(L)

def list5():
    L = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    for i in L:
        for j in i:
            print(j)

def list6():
    L = [10, 23, 40, [9, 3, 4], 6, 7]
    print(L[3][:2])

def list7():
    students = [['rishav', 10], ['akash', 50], ['ram', 80], ['gaurav', 85], ['Akhil', 58]]
    for student in students:
        print(student[0], student[1])

def tuple1():
    t = (11, [22, 33], 44, 55)
    t[1][0] = 100
    print(t)

def tuple2():
    t = ('p', 'y', 't', 'h', 'o', 'n')
    print(''.join(t))

def tuple3():
    s = "Python is the popular programming language"
    words = s.split()
    result = []
    for i in range(0, len(words), 2):
        result.append((words[i], words[i+1]))
    print(result)

def set1():
    s = {10, 20, 30, 40, 50}
    s.difference_update({10, 20, 30})
    print(s)

def set2():
    s1 = {10, 20, 30, 40, 50}
    s2 = {30, 40, 50, 60, 70}
    print("Different elements:", s1.symmetric_difference(s2))
    print("Common elements:", s1.intersection(s2))

def set3():
    s1 = {10, 20, 30, 40, 50}
    s2 = {30, 40, 50, 60, 70}
    print(s1.union(s2))

def set4():
    languages = {'Python', 'Ruby', 'Java', 'C#', 'C', 'c++'}
    for i in languages:
        print(i)

def dict1():
    languages = ['Python', 'Java', 'c#']
    versions = [3, 25, 12]
    print(dict(zip(languages, versions)))

def dict2():
    empl_dict = {
        "name": "Karthik",
        "age": 25,
        "salary": 80000,
        "jobtitle": "Software developer"
    }
    del empl_dict["name"]
    del empl_dict["salary"]
    empl_dict["position"] = empl_dict.pop("jobtitle")
    print(empl_dict)

def dict3():
    questions = {
        "What is the capital of India?": {
            "a": "Mumbai", "b": "Delhi", "c": "Chennai", "d": "Kolkata", "answer": "b"
        },
        "Which language is used for web development?": {
            "a": "HTML", "b": "C", "c": "Java", "d": "Python", "answer": "a"
        },
        "What is 5 + 5?": {
            "a": "15", "b": "20", "c": "10", "d": "5", "answer": "c"
        }
    }
    score = 0
    for question, options in questions.items():
        print("\n", question)
        for key in ["a", "b", "c", "d"]:
            print(key, ":", options[key])
        print("s : Skip")
        print("q : Quit")
        choice = input("Enter your answer: ").lower()
        if choice == "q":
            break
        elif choice == "s":
            print("Question skipped")
        elif choice == options["answer"]:
            score += 1
            print("Correct answer! +1")
        elif choice in ["a", "b", "c", "d"]:
            score -= 1
            print("Wrong answer! -1")
        else:
            print("Invalid choice")
    print("Final score:", score)

while True:
    print("\nMAIN MENU")
    print("1. List Programs")
    print("2. Tuple Programs")
    print("3. Set Programs")
    print("4. Dictionary Programs")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        while True:
            print("\nLIST MENU")
            print("1. Iterate two lists using zip")
            print("2. Replace an item in a list")
            print("3. Remove all occurrences of an item")
            print("4. Insert item into nested list")
            print("5. Iterate through nested list")
            print("6. Print first two elements of sublist")
            print("7. Print student names and grades")
            print("8. Back to Main Menu")

            ch = input("Enter your choice: ")
            if ch == '1':
                list1()
            elif ch == '2':
                list2()
            elif ch == '3':
                list3()
            elif ch == '4':
                list4()
            elif ch == '5':
                list5()
            elif ch == '6':
                list6()
            elif ch == '7':
                list7()
            elif ch == '8':
                break
            else:
                print("Invalid choice")

    elif choice == '2':
        while True:
            print("\nTUPLE MENU")
            print("1. Modify item inside tuple")
            print("2. Convert tuple into string")
            print("3. Convert string into list of tuples")
            print("4. Back to Main Menu")

            ch = input("Enter your choice: ")
            if ch == '1':
                tuple1()
            elif ch == '2':
                tuple2()
            elif ch == '3':
                tuple3()
            elif ch == '4':
                break
            else:
                print("Invalid choice")

    elif choice == '3':
        while True:
            print("\nSET MENU")
            print("1. Remove elements from set")
            print("2. Find different and common elements")
            print("3. Combine two sets without duplicates")
            print("4. Print set elements using for loop")
            print("5. Back to Main Menu")

            ch = input("Enter your choice: ")
            if ch == '1':
                set1()
            elif ch == '2':
                set2()
            elif ch == '3':
                set3()
            elif ch == '4':
                set4()
            elif ch == '5':
                break
            else:
                print("Invalid choice")

    elif choice == '4':
        while True:
            print("\nDICTIONARY MENU")
            print("1. Convert two lists into dictionary")
            print("2. Delete and rename dictionary keys")
            print("3. Quiz program")
            print("4. Back to Main Menu")

            ch = input("Enter your choice: ")
            if ch == '1':
                dict1()
            elif ch == '2':
                dict2()
            elif ch == '3':
                dict3()
            elif ch == '4':
                break
            else:
                print("Invalid choice")

    elif choice == '5':
        print("Thank you!")
        break

    else:
        print("Invalid choice. Try again.")
