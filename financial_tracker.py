allowance = float(input("Enter your monthly allowance: "))
# ask for expenses in different categories
clothes = float(input("Enter your monthly clothing expenses: "))
food = float(input("Enter your monthly food expenses: "))
transportation = float(input("Enter your monthly transportation expenses: "))
groceries = float(input("Enter your monthly grocery expenses: "))
# calculate total expenses
total_expense = clothes + food + transportation + groceries
# calculate remaining balance
remaining_balance = allowance - total_expense
# display the results
if remaining_balance >= 0:
    print(f"You have ${remaining_balance:.2f} left after your expenses.")
elif remaining_balance < 0:
    print(f"You have overspent by ${-remaining_balance:.2f}. Consider reviewing your expenses.")
else: 
    print("Your expenses exactly match your allowance. You have no remaining balance.")