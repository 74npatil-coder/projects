# li=('nikhil','aniket','himanshu','sidhesh')
# for name in li:
#     print(name)

# name='nikhil'
# for n in name:
#     print(n)

# d={'name':'nikhil',
#    'age':18,
#    "education":'B.tech'}
# for i in d:
#     print(i,d[i])

# count=0
# while count<5:
#     print("Good Morning Nikhil!!")
#     break
    # count+=1
# else:
#     print("Get up and Fresh!!")


# from __future__ import print_function
# for i in range(0,5):
#     for j in range(i):
#         print(i,end='')
#     print()

# for i in range(1,8):
#     for j in range(i):
#         print("*",end=' ')
#     print()
# new=[]
# for letter in "nikhilisgreat":
    
#     if letter=="h":
#         continue
#     else:
#         new.append(letter)
# for mynew in new:

#     print(mynew,end='')

# for letter in "nikhil":
#     pass
#     print(letter)

# var=10
# for i in range(10):
#     for j in range(2,10,1):
#         if var %2==0:
#             continue
#         else:
#             var+=1
# print(var)

# n=int(input("enter number of multiplication table:"))
# for i in range(1,11):
#     print(f"{n} X {i} : {n*i}")

# n=int(input("enter number:"))
# fact=1
# for i in range(1,n+1):
#     fact *=i
# print(f"factorial of number is:{fact}")
# num=25
# is_prime=True
# for i in range(2,int(num**0.5)+1):
#     if num%i==0:
#         is_prime=False
#         break
# print(f"{num} is prime {is_prime}")

# n=5
# a,b=0,1
# for i in range(n):
    
#     print(a,end=' ')
#     a,b=b,a+b


# name="nikhil"
# # print(name[::-1])
# # rev="".join(reversed(name))
# # print(rev)
# rev=""
# for nam in name:
#     rev=nam+rev
# print(rev)

# s = "OpenAI"
# rev = ""
# for char in s:
#     rev = char + rev
# print("Reversed:", rev)
# row=int(input("Enter row of start pattern:"))
# for i in range(1,row+1):
#     print(" " * (row-i)+"*" * (2*i-1))

# name='nikhil'
# rev=name[::-1]
# if name==rev:
#     print("Name is palindrome")
# else:
#     print("it is not palindrome")

# num=457
# original=num
# rev=0
# while num>0:
#     digit=num%10
#     rev=rev*10+digit
#     num=num//10


# num=153

# ord=len(str(num))
# original=num
# amns=0
# while num>0:
#     digit=num%10
#     amns+=digit**ord
#     num=num//10
# print(amns)
# if original==amns:
#     print("Number is Amstrong")
# else:
#     print("The nunber is not  Amstrong")


start,end=10,35
for num in range(start,end+1):
    if num>1:
        for i in range(2,int(num**0.5)+1):
            if num%i==0:
                break
        else:
            print(num)