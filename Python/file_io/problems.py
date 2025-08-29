#Write a program to read the text from a given file ‘poems.txt’ and find out
# whether it contains the word ‘twinkle’.

# f = open("poems.txt")
# line = f.read()
# if("twinkle" in line):
#     print("It contains the word Twinkle")
# else:
#     print("It doesnt contains the word Twinkle")

# f.close()

# The game() function in a program lets a user play a game and returns the score
# as an integer. You need to read a file ‘Hi-score.txt’ which is either blank or
# contains the previous Hi-score. You need to write a program to update the Hiscore whenever the game() function breaks the Hi-score.

# import random

# def game():
#     print("You're playing a game..")
#     score = random.randint(1 , 100)
#     with open("highscore.txt") as f:
#         highscore = f.read()
#         if(highscore != ""):
#             highscore = int(highscore)
#         else:
#             highscore = 0
    
#     print(f'Your Score : {score}')
#     if(score > highscore):
#         with open("highscore.txt" , "w") as f:
#             f.write(str(score))
#     return score

# game()

#Write a program to generate multiplication tables from 2 to 20 and write it to the
# different files. Place these files in a folder for a 13 – year old.

# def tables(n):
#     table = " "
#     for i in range(1 , 11):
#         table += f'{n} X {i} = {n * i}\n'
#     with open(f"tables/table_{n}" , "w") as f:
#         f.write(table)

# for i in range(2 , 21):
#     tables(i)

#A file contains a word “Donkey” multiple times. You need to write a program
# which replace this word with ##### by updating the same file. 

# with open("donkey.txt") as f:
#     c = f.read()

# c = c.replace("donkey" , "####")

# with open("donkey.txt" , "w") as r:
#     r.write(c)

#Repeat program 4 for a list of such words to be censored.


# words = ["Donkey" , "bad" , "ganda"]

# with open("donkey.txt") as f:
#     c = f.read()

#     for word in words:
#         c = c.replace(word , "####")

# with open("donkey.txt" , "w") as w:
#     w.write(c)

#Write a program to mine a log file and find out whether it contains ‘python’

# with open("python.txt") as f:
#     c = f.read()
#     if("python" in c):
#         print("The word python is present")
#     else:
#         print("The word python is not present")

# Write a program to find out the line number where python is present from ques 6.

# line_number = 1
# with open("python.txt") as f:
#     for line in f:
#         if "python" in line:
#             print(f"The word 'python' is present in Line {line_number}")
#         line_number += 1

# with open("this.txt") as f:
#     c = f.read()
# with open("copy_this.txt" , "w") as f:
#     f.write(c)


#Write a program to find out whether a file is identical & matches the content of
# another file

# if("this.txt" in "copy_this.txt"):
#         print("Yes the content matches")
# else:
#         print("No the content doesn't match")

#Write a program to wipe out the content of a file using python.

with open("this.txt" , "w") as f:
    c = f.write("")

        





  



        