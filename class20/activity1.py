mydic = {"name" : "ben", "age":17}
print(mydic["age"])

mydic["name"]="sam"
print(mydic)

mydict = {
    "student1" : {"name":"Tom", "age":18},
    "student2" : {"name": "Pearl", "age": 16}
    }

for key,value in mydict.items():
    print(key,value)