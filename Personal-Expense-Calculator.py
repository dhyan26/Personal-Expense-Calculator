
# Personal Expense Calculator

# Accept monthly income
income = float(input("Enter your monthly income: "))
print("Monthly Income:", income)

# Accept expenses
food = float(input("Enter food expenses: "))
travel = float(input("Enter travel expenses: "))
shopping = float(input("Enter shopping expenses: "))
accommodation = float(input("Enter accommodation expenses: "))

# Calculate total expenditure
total_expenses = food + travel + shopping + accommodation
print("Total Expenditure:", total_expenses)

# Calculate remaining balance
remaining_balance = income - total_expenses
print("Remaining Balance:", remaining_balance)

# Calculate percentage of income spent
percentage_spent = (total_expenses / income) * 100
print("Percentage of Income Spent:", percentage_spent, "%")

# Display expense summary
print("Food Expenses:", food)
print("Travel Expenses:", travel)
print("Shopping Expenses:", shopping)
print("Accommodation Expenses:", accommodation)

