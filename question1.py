



def calculate_budget():
  monthly_income= int(input("How much is your monthly income:"))
  rent= int(input("what is your rent amount: "))
  food_expense= int(input("how much is your food expense:"))
  entertainment_expense= int(input("what is your entertainment expense:"))

  total_expense=  rent + food_expense + entertainment_expense
  remaining= monthly_income - total_expense
  
  if remaining < 0:
    print(f""" === BUDGET SUMMARY ===
    Monthly Income: ${monthly_income}
    Total Expenses: ${total_expense}
    Remaining Money: ${remaining}

    Budget Advice: You're overspending! Cut back on expenses.
          """)
    
  elif remaining <100:
    print(f""" === BUDGET SUMMARY ===
    Monthly Income: ${monthly_income}
    Total Expenses: ${total_expense}
    Remaining Money: ${remaining}

    Budget Advice: Your budget is tight. Be careful with spending.
          """)
  else:
    print(f""" === BUDGET SUMMARY ===
    Monthly Income: ${monthly_income}
    Total Expenses: ${total_expense}
    Remaining Money: ${remaining}

    Budget Advice: Great job! You have money left over.
          """)

calculate_budget()

