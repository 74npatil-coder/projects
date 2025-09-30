import random
import string
import time
def generate_password(length=7):
    characters=string.ascii_letters + string.punctuation + string.digits
    password=" ".join(random.choice(characters) for i in range(length))
    return password
VALIDITY=5
current_password=generate_password(5)
password_generated_time=time.time()




print("Password systme is started")
print("Current password is :", current_password)
while True:
    elapsed_time=time.time()-password_generated_time
    if elapsed_time>VALIDITY:
        current_password = generate_password(5)
        password_generated_time=time.time()
        print("\nPassword Changed:")
        print("New password:",current_password)
    user_input=input("\nEnter your password:")
    if user_input==current_password:
        print("Access Granted")
        break
    else:
        print("Wrong Password")



