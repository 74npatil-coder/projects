import random
import string
def generate_password(length):
    character=string.ascii_letters + string.digits+string.punctuation
    newpass="".join(random.choice(character) for i in range(length))
    return newpass
    
length=int(input("Enter password length:"))
password=generate_password(length)
print("Password is generated ",password)