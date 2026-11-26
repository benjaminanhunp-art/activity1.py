try:
    user_input = int(input("Enter your number: "))
    print(type(user_input))

except ValueError as e:
    print("there was an error", e)