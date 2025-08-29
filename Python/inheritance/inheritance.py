class Employee:
    company = "Google"
    
class Programmer:
    company = "Microsoft"

p = Programmer()
e = Employee()
print(p.company , e.company)



#Inheritance
class Employee:
    company = "Google"
    
class Programmer(Employee):
    pass

p = Programmer()
print(p.company)  # Output: Google
