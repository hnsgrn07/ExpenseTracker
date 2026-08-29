import json
import datetime
print("\n--- Welcome to your Personal Expense Tracker ---")

# NEW LOGIC: Attempt to load existing data before the menu starts
try:
    with open(r"C:\Users\Admin\Desktop\Coding\ExpenseTracker\budget_data.json", "r") as file:
        loaded_data = json.load(file)
        accounts = loaded_data["saved_accounts"]
        expenses = loaded_data["saved_expenses"]

        transaction_history = loaded_data.get("history", []) # load history if it exists, otherwise start with an empty list
        print("Past data loaded successfully!")
        
except FileNotFoundError:
    # If the file doesn't exist yet, we start completely fresh
    print("No previous data found. Starting fresh.")
    expenses = []
    accounts = {"Cash": 0.0, "Bank": 0.0, "E-wallet": 0.0}
    transaction_history = [] # initialize an empty transaction history

def log_action(action_type, description, amount, account_used):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    record = {
        "time": timestamp,
        "action": action_type,
        "desc": description,
        "amount": amount,
        "account": account_used
    }
    transaction_history.append(record)

# Main menu loop
while True:
    print("\n----- Personal Expense Tracker -----")
    print("1. Add Expense")
    print("2. View Expenses & Balance")
    print("3. Manage Accounts")
    print("4. View Transaction History")
    print("5. Exit")

    # User choice
    choice = input('Please choose an option (1-5): ')

    # Input Validation using if/elif/else
    # Add Expense
    if choice == '1':
        print("\n--- Add New Expenses ---")
        while True:
            item_name = input("\nWhat did you buy? ").title()
            
            # NEW LOGIC: Ask for the category
            item_category = input("What category is this (e.g., Food, Transport, Entertainment)? ").title()
            
            while True:
                try:
                    item_cost = float(input(f"How much did the {item_name} cost? P"))
                    break 
                except ValueError:
                    print("Invalid input. Please enter a valid number.")
            
            print("\nWhich account did you use?")
            print("1. Cash\n2. Bank\n3. E-wallet")
            
            while True:
                acc_choice = input("Select an option (1-3): ")
                if acc_choice in ['1', '2', '3']:
                    if acc_choice == '1': paying_acc = "Cash"
                    elif acc_choice == '2': paying_acc = "Bank"
                    elif acc_choice == '3': paying_acc = "E-wallet"
                    break 
                else:
                    print("Invalid input. Please type 1, 2, or 3.")
            
            accounts[paying_acc] -= item_cost
            
            # save the category into the dictionary
            new_expense = {
                "item": item_name, 
                "category": item_category, 
                "cost": item_cost, 
                "account": paying_acc
            }
            expenses.append(new_expense)

            log_action("EXPENSE", f"{item_name} [{item_category}]", item_cost, paying_acc) # log the action with category included
            
            print(f"Success! Deducted P{item_cost:,.2f} from {paying_acc} for {item_name} [{item_category}].")
            
            while True:
                add_more = input("\nDo you want to add another expense? (y/n): ").lower()
                if add_more in ['y', 'n']:
                    break 
                else:
                    print("Invalid input. Please type 'y' or 'n'.")
            
            if add_more == 'n':
                break

    # View Expenses & Balance
    elif choice == '2':
        print("\n----- View Expenses & Balance -----")
        net_worth = sum(accounts.values())
        total_spent = 0
        
        if len(expenses) == 0:
            print("You haven't added any expenses yet!")
        else:
            for expense in expenses:
                # Display the category along with the item and cost
                cat = expense.get('category', 'Uncategorized')
                print(f"- {expense['item']} [{cat}]: P{expense['cost']:,.2f}")
                total_spent += expense['cost'] 
                
        remaining_balance = net_worth - total_spent
        
        print("-" * 30)
        print(f"STARTING BUDGET:  P{net_worth:,.2f}")
        print(f"TOTAL SPENT:      P{total_spent:,.2f}")
        print(f"REMAINING BUDGET: P{remaining_balance:,.2f}")

    # NEW LOGIC: The Formatted Account Menu
    elif choice == '3':
        while True:
            # Recalculate net worth dynamically
            net_worth = accounts["Cash"] + accounts["Bank"] + accounts["E-wallet"]
            
            print("\n--- Account ---")
            print(f"Net Worth: P{net_worth:,.2f}")
            print(f"Cash: P{accounts['Cash']:,.2f}")
            print(f"Bank: P{accounts['Bank']:,.2f}")
            print(f"E-wallet: P{accounts['E-wallet']:,.2f}")
            
            print("\nAdd Budget:")
            print("1. Cash\n2. Bank\n3. E-wallet\n4. Back to Main Menu")
            acc_choice = input("Select an option (1-4): ")
            
            if acc_choice in ['1', '2', '3']:
                if acc_choice == '1': selected_acc = "Cash"
                elif acc_choice == '2': selected_acc = "Bank"
                elif acc_choice == '3': selected_acc = "E-wallet"
                
                while True:
                    try:
                        amount = float(input(f"How much are you adding to {selected_acc}? P"))
                        accounts[selected_acc] += amount

                        log_action("FUNDING", "Added Funds", amount, selected_acc) # log the funding action

                        print(f"Success! Added P{amount:,.2f} to {selected_acc}.")
                        break
                    except ValueError:
                        print("Invalid input. Please enter a valid number.")
            
            elif acc_choice == '4':
                break
            else:
                print("Invalid input. Please type 1, 2, 3, or 4.")

    # View Transaction History
    elif choice == '4':
        print("\n--- Transaction History ---")
        if not transaction_history:
            print("No transactions recorded yet.")
        else:
            for record in transaction_history:
                print(f"{record['time']} - {record['action']}: {record['desc']} | Amount: P{record['amount']:,.2f} | Account: {record['account']}")

    elif choice == '5':
        print("\nSaving your data...")
        # Save expenses to a JSON file
        data_to_save = {
            'saved_expenses': expenses,
            'saved_accounts': accounts,
            'history': transaction_history
        }
        with open(r"C:\Users\Admin\Desktop\Coding\ExpenseTracker\budget_data.json", "w") as f:
            json.dump(data_to_save, f)
        print("\nData saved successfully!")
        print("\nExiting the tracker. Goodbye!")
        break # This stops the loop and ends the program
    else:
        print("\nInvalid input. Please type 1, 2, 3, 4, or 5.")