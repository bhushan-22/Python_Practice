import random

computer = random.choice([1 , 0 , -1])
youstr = input("Enter Your Choice : ")
youDict = {"s" : 1 , "w" : -1 , "g" : 0}
reverseDict = {1 : "Snake" , -1 : "Water" , 0 : "Gun"}

you = youDict.get(youstr)

print(f'You chose : {reverseDict.get(you)}\nComputer Chose : {reverseDict.get(computer)}')

if(you == computer):
    print("Its a Draw!")
else:
    if(computer == 1 and you == 0):
        print("You Win!")
    elif(computer == 1 and you == -1):
        print("You Lose!")
    elif(computer == -1 and you == 1):
        print("You Win!")
    elif(computer == -1 and you == 0):
        print("You Lose!")
    elif(computer == 0 and you == 1):
        print("You Lose!")
    elif(computer == 0 and you == -1):
        print("You Win!")
    else:
        print("Something Went wrong!")