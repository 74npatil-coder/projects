# bill = float(input("Enter the bill amount: $"))
# tip_percent = float(input("Enter tip percentage (e.g., 15 for 15%): "))

# tip = (tip_percent / 100) * bill
# total = bill + tip

# print(f"Tip: ${tip:.2f}")
# print(f"Total amount to pay: ${total:.2f}")


bill=float(input("Enter the amount"))
discount=float(input("enter the discount percentage"))
total1=bill*(discount/100)
total2=bill-total1
print(f"your discount bill is {total2}")