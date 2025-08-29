# # Write a program to find the greatest of four numbers entered by the user.

a = int(input("Enter 1st number : "))
b = int(input("Enter 2nd number : "))
c = int(input("Enter 3rd number : "))
d = int(input("Enter 4th number : "))

if(a >= b and a >= c and a >= d):
    print(f'{a} is greater!')
elif(b >= a and b >= c and b >= d):
    print(f'{b} is greater!')
elif(c >= a and c >= b and c >= d):
    print(f'{c} is greater!')
else:
    print(f'{d} is greater!')

# Write a program to find out whether a student has passed or failed if it requires a
# total of 40% and at least 33% in each subject to pass. Assume 3 subjects and
# take marks as an input from the user.

a = float(input("Enter your English Marks : "))
b = float(input("Enter your Maths Marks : "))
c = float(input("Enter your Science Marks : "))

total = (a + b + c) / 3

if a >= 33 and b >= 33 and c >= 33 and total >= 40:
    print(f'Student has been passed with {total}%')
else:
    print(f'Student has been failed with {total}%')


# A spam comment is defined as a text containing following keywords:
# “Make a lot of money”, “buy now”, “subscribe this”, “click this”. Write a program
# to detect these spams.

# p1 = "Make a lot of money"
# p2 = "buy now"
# p3 = "subscribe this"
# p4 = "click this"

# comment = input("Enter any comment : ")

# if(p1 in comment or p2 in comment or p3 in comment or p4 in comment):
#     print("This comment is a spam")
# else:
#     print("This comment is not a spam")

# Write a program to find whether a given username contains less than 10
# characters or not.

username = input("Enter any username : ")

if(len(username) < 10):
    print("Username contains less than 10 characters")
elif(len(username) == 10):
    print("Username contains 10 characters")
else:
    print("Username contains more than 10 characters")

# Write a program which finds out whether a given name is present in a list or not.

list = ["Bhushan" , "Chetan" , "Aditya" , "Nirbhay" , "Ajinkya"]

name = input("Enter your name : ")

if(name in list):
    print("You are in the list!")
else:
    print("You are not in the list")

# Write a program to calculate the grade of a student from his marks from the
# following scheme:
# 90 – 100 => Ex
# 80 – 90 => A
# 70 – 80 => B
# 60 – 70 =>C
# 50 – 60 => D
# <50 => F

marks = int(input("Enter your marks : "))

if(marks > 90):
    print("Your Grade is Ex!")
elif(80 < marks < 90):
    print("Your Grade is A!")
elif(70 < marks < 80):
    print("Your Grade is B!")
elif(60 < marks < 70):
    print("Your Grade is C!")
elif(50 < marks < 60):
    print("Your Grade is D!")
elif(marks < 50):
    print("Your Grade is F! Try Again next year.")

# Write a program to find out whether a given post is talking about “Harry” or not.

name = "Harry"

post = input("Enter any post : ")

if(name in post):
    print("Given post is about harry")
else:
    print('Given post is not about Harry')