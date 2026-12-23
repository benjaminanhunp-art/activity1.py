
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    return a / b

try:
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    operation = input("Choose operation (+, -, *, /): ")

    if operation == "+":
        result = add(num1, num2)

    elif operation == "-":
        result = subtract(num1, num2)

    elif operation == "*":
        result = multiply(num1, num2)

    elif operation == "/":
        result = divide(num1, num2)

    else:
        raise ValueError("Invalid operation!")

    print("Result:", result)

except ValueError:
    print("Error: Please enter valid numbers and an operation.")

except ZeroDivisionError:
    print("Error: Cannot divide by zero!")

finally:
    print("Calculator finished.")
