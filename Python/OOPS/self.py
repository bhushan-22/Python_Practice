class Employee:
    name = "Bhushan"
    lang = "Python"

    def __init__(self , name , salary , language):
        print("Hellooo")
        self.name = name
        self.salary = salary
        self.language = language

    @staticmethod
    def getInfo():
        print(f"The name is {bhushan.name} and language is {bhushan.lang}" )

bhushan = Employee("Aditya" , 120000 , "Python")
print(bhushan.name , bhushan.salary , bhushan.language)
bhushan.getInfo()
bhushan.name = "Chetan"
