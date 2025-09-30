import random
print("Welcome to the number gussing game!!!")
attemp=0
chance=5
print(f"Your have to {chance} chances to guess the correct number betweem (1,20)")
computer=random.randint(1,20)

while attemp<chance:
    guess=int(input("Guess the number:"))
    attemp+=1
    if guess==computer:
        print("Congragulation correct guess🎉🎉")
        break
    elif guess>computer:
        print("Your enter greater number.. please enter small number")
    elif guess<computer:
        print("Your enter smaller number.. please enter higher number")
    
        
else:
    print("Opps sorry!! Game over")
    print(f"Correvt number is {computer}")


    
