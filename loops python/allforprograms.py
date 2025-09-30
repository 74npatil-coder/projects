# 🔰 Beginner Level
# # 1. Print numbers from 1 to 10
# for i in range(1, 11):
#     print(i)

# # 2. Sum of first 10 natural numbers
# total = 0
# for i in range(1, 11):
#     total += i
# print("Sum:", total)

# # 3. Print multiplication table of a number (e.g., 5)
# num = 5
# for i in range(1, 11):
#     print(f"{num} x {i} = {num*i}")

# # 🟡 Intermediate Level
# # 4. Factorial of a number
# num = 5
# fact = 1
# for i in range(1, num + 1):
#     fact *= i
# print("Factorial:", fact)

# # 5. Check if a number is prime
# num = 29
# is_prime = True

# for i in range(2, int(num**0.5)+1):
#     if num % i == 0:
#         is_prime = False
#         break

# print(f"{num} is prime?" , is_prime)

# 6. Fibonacci series up to n terms
# n = 10
# a, b = 0, 1
# for _ in range(n):
#     print(a, end=' ')
#     a, b = b, a + b

# 7. Reverse a string using for loop
# s = "OpenAI"
# rev = ""
# for char in s:
#     rev = char + rev
# print("Reversed:", rev)

# 🔷 Advanced Level
# 8. Print a pyramid pattern
# rows = 5
# for i in range(1, rows + 1):
#     print(' ' * (rows - i) + '*' * (2 * i - 1))

# 9. Check if a string is a palindrome
# s = "radar"
# is_palindrome = True

# for i in range(len(s) // 2):
#     if s[i] != s[-(i + 1)]:
#         is_palindrome = False
#         break

# print("Is palindrome?", is_palindrome)

# # 10. Armstrong number between 100 to 999
# for num in range(100, 1000):
#     sum_of_cubes = 0
#     for digit in str(num):
#         sum_of_cubes += int(digit) ** 3
#     if sum_of_cubes == num:
#         print(num, "is an Armstrong number")

# # 🔥 Very Advanced / Complex Level
# 11. Find all prime numbers in a range using for loop
# start, end = 10, 50
# for num in range(start, end + 1):
#     if num > 1:
#         for i in range(2, int(num**0.5)+1):
#             if num % i == 0:
#                 break
#         else:
#             print(num, end=' ')

# # 12. Matrix transpose using nested for loops
# matrix = [
#     [1, 2, 3],
#     [4, 5, 6]
# ]
# rows = len(matrix)
# cols = len(matrix[0])

# transpose = []
# for i in range(cols):
#     new_row = []
#     for j in range(rows):
#         new_row.append(matrix[j][i])
#     transpose.append(new_row)

# print("Transpose:", transpose)

# # 13. Create Pascal’s Triangle
# rows = 6
# for i in range(rows):
#     val = 1
#     for j in range(rows - i - 1):
#         print(" ", end=" ")
#     for j in range(i + 1):
#         print(val, end=" ")
#         val = val * (i - j) // (j + 1)
#     print()

# # 14. Print all substrings of a string using for loops
# s = "abc"
# for i in range(len(s)):
#     for j in range(i + 1, len(s) + 1):
#         print(s[i:j])

# # 15. Find the frequency of each character in a string
# s = "mississippi"
# freq = {}

# for char in s:
#     if char in freq:
#         freq[char] += 1
#     else:
#         freq[char] = 1

# print(freq)

