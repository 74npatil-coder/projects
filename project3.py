student={}
while True:
    print("1.ADD STUDENT\n2.SHOW STUDENT\n3.EXIT")
    choice=input("Enter your choice:")
    if choice=="1":
        name=input("Enter student name:")
        marks=float(input("Enter student marks:"))
        student[name]=marks
    elif choice=="2":
        for name,marks in student.items():
            grade='A' if marks>=80 else'B' if marks>=60 else 'C'
            print(f"Name:{name} marks:{marks} grade:{grade}")
    elif choice=="3":
        break
    else:
        print("Invalud choice!!!")
        continue