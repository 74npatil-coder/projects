# count = 1
# while count <= 5:
#     print(count)
#     count += 1


# num = -1
# while num < 0:
#     num = int(input("Enter a positive number: "))

# while True:
#     user_input = input("Type 'exit' to stop: ")
#     if user_input.lower() == 'exit':
#         break
#     print("You typed:", user_input)


# while True:
#     user=input("Enter whichi your want to print(q to quite):").lower()
#     if user=="q":
#         break
#     print(f"your type{user}")

# i=1
# while i<=10:
#     j=1
#     while j<=10:
#         print(i*j,end='\t')
#         j+=1
#     print()
#     i+=1


# num = int(input("Enter a number: "))

# if num < 2:
#     print("Not a prime number")
# else:
#     i = 2
#     is_prime = True
#     while i * i <= num:
#         if num % i == 0:
#             is_prime = False
#             break
#         i += 1

#     if is_prime:
#         print("Prime number")
#     else:
#         print("Not a prime number")


# while True:
#     num=int(input("Enter the number:"))
#     is_prime=True
#     if num<2:
#         print("The number is not prime")
#     else:
#         i=2
#         while i*i<=num:
#             if num%i==0:
#                 is_prime=False
#                 break
#             i+=1
#         if is_prime:
#             print("the numbr is prime")
#         else:
#             print("the numbr is not prime")



# num=input("enter name:")
# rev=""
# while 1<=len(num):
#     rev=num+rev
# print(rev)

# num = int(input("Enter a number: "))
# reversed_num = 0

# while num != 0:
#     digit = num % 10
#     reversed_num = reversed_num * 10 + digit
#     num //= 10

# print("Reversed number:", reversed_num)



# num=int(input("enter the number :"))
# rev=0
# while num!=0:
#     digit=num%10
#     rev=rev*10+digit
#     num=num//10

# print(rev)


# import time

# seconds = int(input("Enter countdown time in seconds: "))

# while seconds:
#     print(f"Time left: {seconds} seconds")
#     time.sleep(1)
#     seconds -= 1

# print("Time's up!")




# n = int(input("Enter number of terms: "))
# a, b = 0, 1
# count = 0

# while count < n:
#     print(a, end=' ')
#     a, b = b, a + b
#     count += 1




# import time

# seconds = int(input("Enter countdown time in seconds: "))

# while seconds:
#     print(f"Time left: {seconds} seconds")
#     time.sleep(1)
#     seconds -= 1

# print("Time's up!")





# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))

# while b != 0:
#     a, b = b, a % b

# print("GCD is", a)


s = "   Gfg   "
print(s.strip())    

s = "Python is fun"
print(s.replace("is", "awesome"))