class Employee:
    name = "Bhushan"
    lang = "Python"

bhushan = Employee()
bhushan.lang = "Java"
print(bhushan.name , bhushan.lang)

chetan = Employee()
chetan.name = "Chetan"
chetan.lang = "C++"
print(chetan.name ,chetan.lang)

# instance attribute has more priority than class attribute,it 1st checks that attribute is present in instance..if not..he'll print the class's attribute

#name is an object attribute and gender , caste are class attribute as they belong to class.