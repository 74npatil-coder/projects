# Add tasks

# View tasks

# Remove tasks

# Exit the app


def showoptions():
    print("1.ADD TASKS\n2.VIEW TASKS\n3.REMOVE TASKS\n4.EXIT ")

def addtask():
    work=input("enter work name:")
    TASK.append(work)
def view():
    for task in TASK:
        print(task)
def remove():
    reme=int(input("Enter the index number to romover tasks:"))
    TASK.pop(reme)
TASK=[]
while True:
    showoptions()
    choice=input("Enter your choice:")
    if choice=="1":
        addtask()
    elif choice=="2":
        view()
    elif choice=="3":
        remove()
    elif choice=='4':
        break
    else:
        print("Invalaid input")
        continue