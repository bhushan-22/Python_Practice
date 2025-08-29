f = open("hello.txt")
lines = f.readline()
print(lines.strip()) #normal
f.close()

# f = open("hello.txt")
# line = f.readline()
# while(line != ""):    #using while loop
#     print(line.strip())
#     line = f.readline()
# f.close()

# f = open("hello.txt")
# line = f.readlines()
# print(line)  #normal

# f = open("hello.txt", "r")
# lines = f.readlines()    #using for loop
# for line in lines:
#     print(line.strip())
# f.close()