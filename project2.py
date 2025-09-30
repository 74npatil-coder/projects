import random
print("Welcome to the rock,paper,season game!!!")
choices=['r','p','s']
total=0
ccount=0
ycount=0
while total<3:
    computer=random.choice(choices)
    guess=input("Enter your choice:").lower()
    total+=1
    print(f"computer choice {computer}")
    if guess==computer:
        print("The match is tie")
        continue
        
    if guess not in choices:
        print("Invalid input")
        continue
    else:
        if guess=='r' and computer=='p'  or guess=='p' and computer=='s' or guess=='s' and computer=='r':
            print("Your win!!")
            ycount+=1
        else:
            print("You loose!!")
            ccount+=1

if ycount>ccount:
    print("i am win the match")
else:
    print("computer win the match")