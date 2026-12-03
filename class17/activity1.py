def add(a,b):
    print(a+b)

def minus(a,b):
    print(a-b)

def multiply(a,b):
    print(a*b)

def divide(a,b):
    print(a/b)

while True :
    a = int(input("Enter the first number: "))
    b = int(input("Enter the second number: "))
    calculation = input("Enter your calculation: ")

    if calculation == "add":
        add(a,b)

    elif calculation == "minus":
        minus(a,b)

    elif calculation == "multiply":
        multiply(a,b)

    elif calculation == "divide":
        divide(a,b)

    else:
        print("You didnt enter a valid calculation")