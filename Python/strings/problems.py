# Write a python program to display a user entered name followed by Good
# Afternoon using input () function.

name = input("Enter your name : ")
print(f'Good Afternoon,{name}!')

# Write a program to fill in a letter template given below with name and date.


letter = '''
        Dear Name,
        You are selected!
        Date
        '''
letter = letter.replace("Name", "Bhushan")
letter = letter.replace("Date", "18/06/2025")

print(letter)

# Write a program to detect double space in a string.

name = "Bhushan  is  a  good  boy"
detect = name.replace(" " , " ")
print(detect)  #Strings are always immutable , means the original string will not change even if we do multiple operations on it.