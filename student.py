
def calculate_result(name,*marks,**student_info):
    total=sum(marks)
    average=total/len(marks)

    if average>=90:
        grade="A"
    elif average>=80:
        grade="B"
    elif average>=70:
        grade="C"
    elif average>=60:
        grade="D"
    else:
        grade="F"

    print("\nStudent Name:",name)
    print("Marks:",marks)
    print("Total Marks:",total)
    print("Average:",average)
    print("Grade:",grade)
    print("Additional Information:")

    for key,value in student_info.items():
        print(key,":",value)


name=input("Enter student name: ")
n=int(input("Enter number of subjects: "))
marks=[]

for i in range(n):
    mark=float(input("Enter mark: "))
    marks.append(mark)

student_info={}
m=int(input("Enter number of additional details: "))

for i in range(m):
    key=input("Enter detail name: ")
    value=input("Enter detail value: ")
    student_info[key]=value

calculate_result(name,*marks,**student_info)
