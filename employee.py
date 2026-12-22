
def employee_report(name,*skills,**details):
    print("\nEmployee Name:",name)
    print("Technical Skills:")
    for skill in skills:
        print("-",skill)
    print("Additional Information:")
    for key,value in details.items():
        print(key,":",value)


name=input("Enter employee name: ")
n=int(input("Enter number of skills: "))
skills=[]

for i in range(n):
    skill=input("Enter skill: ")
    skills.append(skill)

details={}
m=int(input("Enter number of additional details: "))

for i in range(m):
    key=input("Enter detail name: ")
    value=input("Enter detail value: ")
    details[key]=value

employee_report(name,*skills,**details)
