def calculate_due(bill_amount, paid_amount):
    due_amount = bill_amount - paid_amount
    return due_amount


bill = float(input("Enter the total bill amount: "))
paid = float(input("Enter the amount paid: "))

due = calculate_due(bill, paid)

print("Customer Due Amount =", due)

