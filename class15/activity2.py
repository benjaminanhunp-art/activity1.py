try:
    user_input = int(input("Enter your number: "))
    print(type(user_input))

except ValueError as e:
    print("There was a Value Error: ", e)

except ZeroDivisionError as e:
    print("There was a Zero Division Error: ",e)

except Exception as e:
    print("There was an Exception: ",e)