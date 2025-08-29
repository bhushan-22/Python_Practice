# #. Write a program using functions to find greatest of three numbers.

# def greatest(a , b , c):
#     if(a > b and a > c):
#         return a
#     elif(b > a and b > c):
#         return b
#     else:
#         return c

# a = int(input("Enter 1st number : "))
# b = int(input("Enter 2nd number : "))
# c = int(input("Enter 3rd number : "))

# print(f'Greatest number is {greatest(a , b , c)}')

#Write a python program using function to convert Celsius to Fahrenheit.

# def conversion(celcius):
#     fahrenhite = (1.8 * celcius) + 32
#     return fahrenhite

# celcius = float(input("Enter celcius temperature : "))
# result = conversion(celcius)
# print(f'Fahrenhite temperature is : {result}')

# def conversion(fahrenhite):
#     celcius = (fahrenhite - 32) * (5/9)
#     return celcius

# fahrenhite = float(input("Enter fahrenhite temperature : "))
# result = conversion(fahrenhite)
# print(f"Celcius temperature is : {result}")

# def pattern(n):
#     if n == 0:
#         return ""
#     print("*" * n)
#     pattern(n - 1)

# n = int(input("Enter a number : "))

# def sum(n):
#     if n == 0:
#         return 0
#     elif n == 1:
#         return 1
#     else:
#         return n + sum(n - 1)

# n = int(input("Enter a number : "))
# print(f'Sum is {sum(n)}')

#6. Write a python function which converts inches to cms.

# def conversion(n):
#     cms = 2.54 * n
#     return cms

# n = int(input("Enter inches : "))
# print(f'{n} inches = {conversion(n)} cms')

#Write a python function to print multiplication table of a given number.

def table(n,i=1):
    if i > 10:
        return 
    print(f'{n} x {i} = {n * i}')
    table(n , i + 1)

n = int(input("Enter a number : "))
table(n)

    

