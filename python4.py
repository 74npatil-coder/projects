def calculator():
    print("simple calcualtor")
    num1=float(input("Enter the first value:"))
    num2=float(input("Enter the second value:"))
    
    o=input("selct operator (+,*,-,/)")
    if o=="+":
        print(num1+num2)
    elif o=="*":
        print(num1*num2)
    elif o=="-":
        print(num1-num2)
    elif o=="/":
        try:
            print(num1/num2)
        except ZeroDivisionError :
            print("Your cant divide by zero")
    else:
        print("Invalid input")
   
while True:
    
    calculator()
    
