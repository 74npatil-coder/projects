# n=int(input("Enter a number:"))
# original=n
# rev=0
# while n>0:
#     digit=n%10
#     rev=rev*10+digit
#     n=n//10
# print(rev)
# if original==rev:
#     print("number is palindrome")
# else:
#     print("number is not palindrome")


# def fibonacii(n):
#     a,b=0,1
#     for i in range(n+1):
#         print(a,end=' ')
#         a,b=b,b+a
# fibonacii(10)

# def check_vowel(string):
#     vowels="aeiouAEIOU"
#     count=0
#     for name in string:
#         if name in vowels:
#             count+=1
#     return count
# string=input("Enter the string:")
# print("vowel in string",check_vowel(string))

# def is_prime(n):
    
#     if n<2:
#         return False
#     for i in range(2,int(n**0.5)+1):
#         if n%i==0:
#             return False
            
   
#     return True

# for n in range(10,30):
#     if is_prime(n):
#         print(n,end=" ")


# def second_largest(nums):
#     largest = second = float('-inf')
    
#     for num in nums:
#         if num > largest:
#             second = largest
#             largest = num
#         elif num > second and num != largest:
#             second = num

#     if second == float('-inf'):
#         return None  # No second largest found
#     return second

# # Example usage
# numbers = [10, 20, 4, 45, 9, 9]
# print("Second largest:", second_largest(numbers))


# def calculate_avg(marks):
#     total=sum(marks)
#     avg=total/len(marks)
#     return avg
# def determine_grade(avg):
#     if avg>=90:
#         return "A"
#     elif avg>=80:
#         return "B"
#     elif avg>=70:
#         return "C"
#     elif avg>=60:
#         return "D"
#     else:
#         return "F"
# marks=[]
# print("ENTER THE 5 SUBJECTS MARKS (OUT OF 100)")
# for i in range(5):
#     score=int(input(f"enter marks-{i+1}:"))
#     marks.append(score)

# avg_marks=calculate_avg(marks)
# det_grade=determine_grade(avg_marks)
# print("----------Result----------")
# print(f"Average score {avg_marks}")
# print(f"Grade {det_grade}")


marks=[]
print("Enter 5 subject marks")
for i in range(5):
    mark=int(input(f"marks {i+1}:"))
    marks.append(mark)

def avg_mark(marks):
    mar=sum(marks)
    avg=mar/len(marks)
    return avg
def determine_grade(avg):
    if avg>=90:
        return "A"
    if avg>=80:
        return "B"
    if avg>=70:
        return "C"
    if avg>=60:
        return "D"
    else:
        return "F"

newavg=avg_mark(marks)
ngrade=determine_grade(newavg)
print("--------Result-------")
print(f'Avg marks {newavg}')
print(f"grade {ngrade}")