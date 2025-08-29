# Write a program to print multiplication table of a given number using for loop

# a = 10

# for i in range(1 , 11):
#     print(f' {a} X {i} = {a * i}')

# Write a program to greet all the person names stored in a list ‘l’ and which starts
# with S.
# l = ["Harry", "Soham", "Sachin", "Rahul"]

# l = ["Harry", "Soham", "Sachin", "Rahul"]

# for i in l:
#     if(i.startswith("S")):
#         print(f'Good morning {i}')

# t = int(input("Enter a number : "))

# i = 1

# while(i < 11):
#     print(f'{t} x {i} = {t * i}')
#     i += 1

#Write a program to find whether a given number is prime or not.

# n = int(input("Enter a number to check its prime or not : "))

# for i in range(2 , n):
#     if(n % i == 0):
#         print("Number is not prime")
#         break
# else:
#     print("Number is prime")

#Write a program to find the sum of first n natural numbers using while loop.

# n = int(input("Enter a number : "))
# i = 1
# sum = 0
# while(i <= n):
#     sum += i
#     i += 1
# print(sum)


#factorial

# n = int(input("Enter a number to find its factorial : "))

# i = 1
# mul = 1
# while(i <= n):
#     mul = mul * i
#     i += 1
# print(f'Factorial of {n} is : {mul}')

# n = int(input("Enter a number : "))
# mul = 1
# for i in range(1 , n + 1):
#     mul = mul * i
# print(mul)

# Write a program to print the following star pattern.
#  *
# ***
#***** for n = 3


# n = int(input("Enter a number : "))

# for i in range(1 , n + 1):
#     print(" " * (n - i), end = "")
#     print("*" * (2 * i - 1) , end = "")
#     print("")

# #Write a program to print the following star pattern:
# *
# **
# *** for n = 3

# n = int(input("Enter a number : "))

# for i in range(1 , n + 1):
#     print(" " * (n - 1) , end = "")
#     print("*" * (i), end = "")
#     print(" ")

# Write a program to print the following star pattern.
# * * *
# *   *for n = 3
# * * *
# n = int(input("Enter a number : "))

# for i in range(1, n + 1):
#     if i == 1 or i == n:
#         print("* " * n)   # space after *
#     else:
#         print("*", end=" ")
#         print("  " * (n - 2), end="")  # double space
#         print("*")

#Write a program to print multiplication table of n using for loops in reversed
# order.
a = 10
i = 10

while(i >= 1):
    print(f'{a} X {i} = {a * i}')
    i = i - 1






    
