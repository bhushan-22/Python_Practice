a = int(input("Enter your age : "))

if(a % 2 == 0):
    print("a is even")
else:
    print("a is odd")
if(a >= 18):
    print("You are Above 18,You can Vote!")
elif(a <= 0):
    print("Please enter valid age!")
else:
    print("You are under 18,You can't Vote!")