library={"PYTHON":True, "AI":True, "MACHINE LEARNING":True}
while True:
    print("1.SHOW BOOK DETAILS \n2.BORROW BOOK\n3.RETURN BOOK\n4.EXIT")
    choice=input("Enter your choice:").upper()
    if choice=="1":
        for books,availabe in library.items():
            check='AVAILABLE' if availabe else "NOT AVAILABLE"
            print(books,check)
    elif choice=="2":
        if choice in library and library[choice]:
            library[choice]=False
            print(f"YOUR BORROW BOOK {choice}")
        else:
            print("BOOK NOT AVAIALBE")
    elif choice=="3":
        check=input("Enter")