
def shutdown():
    answer = input("Do you want to shut down the system? (Yes/No): ")

    if answer == "Yes":
        print("Shutting down")
    elif answer == "No":
        print("cancel shutdown")
    else:
        print("Sorry")

shutdown()
