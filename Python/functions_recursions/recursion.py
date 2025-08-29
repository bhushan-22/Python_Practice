# def factorial(n):
#     if(n == 0 or n == 1):
#         return 1
#     else:
#         return n * factorial(n - 1)

# n = int(input("Enter a number : "))
# print(f'Factorial of {n} is : {factorial(n)}')

# def fibonacci(n):
#     if (n == 0):
#         return 0
#     elif (n == 1):
#         return 1
#     else:
#         return fibonacci(n - 1) + fibonacci(n - 2)
    
# for i in range(50):
#     print(fibonacci(i) , end = " ")

# def sum(n):
#     if n == 0:
#         return 0
#     elif n == 1:
#         return 1
#     else:
#         return n + sum(n - 1)

# n = int(input("Enter a number : "))
# print(f'Sum is {sum(n)}')

# def mul(n):
#     if n == 0:
#         return 1
#     elif n == 1:
#         return 1
#     else:
#         return n * mul(n - 1)

# n = int(input("Enter a number to find its factorial : "))
# print(f'Factorial of {n} is {mul(n)}')


def reverse_string(n):
    if len(n) == 0:
        return ""
    else:
        return reverse_string(n[1 : ]) + n[0]

n = input("Enter a string : ")
print(f'Reversed string is : {reverse_string(n)} ')