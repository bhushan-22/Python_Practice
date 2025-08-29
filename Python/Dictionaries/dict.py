# name = {
#     "Bhushan" : 100,
#     "Chetan"  : 99,
#     "Aditya" : 98,
# }

# print(name.keys())
# name.update({"Bhushan" : 95})
# print(name)
# print(name.get("Bhushan"))  #none(avoids crashing)
# print(name["Bhushan"])  #error (because of direct using of "[]" it will return an error)
# name.clear()
# print(name)

# name = {
#     "Bhushan" : 100,
#     "Chetan"  : 99,
#     "Aditya" : 98,
# }

# print(name)

# name.pop("Chetan")
# print(name)

d = {'a': 10, 'b': 20}
# print(d.pop('a'))  
print(d.popitem())     
print(d)      
