def main():
    print("\t\t💲💲 Welcome to Expense Tracker💲💲\n")
    main_menu()
    #file_path = "expenses.csv"
    #budget = 10000
    # Getting user expense
    #user_expense = get_user_expense()
    
    # Storing in csv file
    #store_user_expense(user_expense, file_path)
    
    # Summarize the data
    #summarize_expense(user_expense, file_path, budget)
    
    
def get_user_expense():
    # Input name
    name = input("Enter the name of the expense: ")
    
    # Input Amount
    amount = int(input("Enter the amount: "))
    
    # Input category
    categories = {
        1 : "🍔 Food",
        2 : "🚗 Travel",
        3 : "💊 Medical",
        4 : "🏚️ House",
        5 : "🪁 Entertainment",
        6 : "Misc"
    }
    print("Select the category:")
    
    while True:
        for i in categories:
            print(f"{i}.{categories[i]}")
        category = int(input("Enter the category value: "))
        
        if category in categories:
            return Expense(name, categories[category], amount)
        else:
            print("Enter the valid category value")

def store_user_expense(expense : Expense, path):
    
    with open(path,"a",encoding='utf-8') as f:
        f.write(f"{expense.name},{expense.category},{expense.amount}\n")
    print(f"Stored {expense.name} to {path}\n")
    input("\npress any key to continue.....")
    

def summarize_expense(expense : Expense, path, budget):
    if not expense:
        print("No Expenses to summarize")
        input("Press any key to continue")
        return
    expenses = []
    
    # Opening the expenses.csv
    with open(path, "r",encoding='utf-8') as f:
        lines = f.readlines()
        for line in lines:
            exp_name, exp_cat, exp_amount = line.strip().split(",")
            line_expense = Expense(exp_name, exp_cat, exp_amount)
            expenses.append(line_expense)
    
    
    # Summarizing the expenses
    
    expense_by_cat = {}
    for expense in expenses:
        if expense.category not in expense_by_cat:
            
            expense_by_cat[expense.category] = int(expense.amount)
        else:
            expense_by_cat[expense.category] += int(expense.amount)
    print(f"\n\t\tSummary Of Expenses\n ")
    
    #Printing the expenses
    for i in expense_by_cat:
        print(f"{i}:{expense_by_cat[i]} Rs")
    
    total_expenses = sum(expense_by_cat[i] for i in expense_by_cat)
    print(f"\nTotal Expenses : {total_expenses} ", end="")
    
    balance = budget-total_expenses
    print(f"\tBalance: {balance}")
    input("\npress any key to continue.....")
    
def main_menu():
    budget = None
    file_path = "expenses.csv"
    user_expense = None
    while True:
        print("*****Main Menu*****")
        actions = {
            1:"Enter Budget",
            2:"Add an expense",
            3:"View expense summary",
            4:"Enter file path",
            5:"Exit"
        }
        for i in actions:
            print(f"{i}.{actions[i]}")
        selected_input = int(input("Enter a value: "))
        
        if selected_input == 1:
            budget = get_budget()
            
        elif selected_input == 2:
            user_expense = get_user_expense()
            store_user_expense(user_expense,file_path)
            
        elif selected_input == 3:
            summarize_expense(user_expense,file_path,budget)
            
        elif selected_input == 4:
            file_path = input("Enter file path:")
            print(f"{file_path} saved as filepath")
        
        elif selected_input == 5:
            break
        else:
            print("Enter a valid input")
            
                
        
        
def get_budget():
    budget = int(input("Enter the budget amount: "))
    input("\npress any key to continue.....")
    return budget

def show_budget(budget):
    if not budget:
        budget = get_budget()
    print(f"Budget:{budget}")

            


class Expense():
    def __init__(self, name, category, amount):
        self.name = name
        self.category = category
        self.amount = amount
        
    def __repr__(self):
        return f"<Expense: {self.name}, {self.category}, {self.amount}Rs>"

if __name__ == "__main__":
    main()