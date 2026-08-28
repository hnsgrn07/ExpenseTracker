import json

print("\n--- Welcome to your Personal Expense Tracker ---")

# NEW LOGIC: Attempt to load existing data before the menu starts
try:
    with open(r"C:\Users\Admin\Desktop\Coding\ExpenseTracker\budget_data.json", "r") as file:
        loaded_data = json.load(file)
        accounts = loaded_data["saved_accounts"]
        expenses = loaded_data["saved_expenses"]
        print("Past data loaded successfully!")
        
except FileNotFoundError:
    # If the file doesn't exist yet, we start completely fresh
    print("No previous data found. Starting fresh.")
    expenses = []
    accounts = {"Cash": 0.0, "Bank": 0.0, "E-wallet": 0.0}

# Main menu loop
while True:
    print("\n----- Personal Expense Tracker -----")
    print("1. Add Expense")
    print("2. View Expenses & Balance")
    print("3. Manage Accounts")
    print("4. Exit")

    # User choice
    choice = input('Please choose an option (1-4): ')

    # Input Validation using if/elif/else
    # Add Expense
    if choice == '1':
        print("\n----- Add Expense -----")
        while True:
            item_name = input("Enter the item name: ").title()

            while True:
                item_cost = float(input("Enter the item cost: "))
                try:
                    # Validate that the cost is a number
                    float(item_cost)
                    break  # Exit the loop if valid
                except ValueError:
                    print("Invalid input. Please enter a numeric value for the cost.")

            print("\nWhich account did you use?")
            print("1. Cash")
            print("2. Bank")
            print("3. E-wallet")
            
            while True:
                acc_choice = input("Select an option (1-3): ")
                if acc_choice in ['1', '2', '3']:
                    if acc_choice == '1': paying_acc = "Cash"
                    elif acc_choice == '2': paying_acc = "Bank"
                    elif acc_choice == '3': paying_acc = "E-wallet"
                    break # Breaks the account selection loop
                else:
                    print("Invalid input. Please type 1, 2, or 3.")
            
            # Deduction from the selected account
            accounts[paying_acc] -= item_cost

            new_expense = {'item': item_name,'cost': item_cost, 'account': paying_acc}
            expenses.append(new_expense)

            #Output Confirmation
            print(f"\nExpense added: {item_name} - ₱{item_cost:,.2f}")

            while True:
                add_another = input("Do you want to add another expense? (y/n): ").lower()
                if add_another == 'y' or  add_another == 'n':
                    break  # Go back to the main menu
                else:
                    print("Invalid input. Please enter 'y' for yes or 'n' for no.")

            if add_another == 'n':
                break  # Continue to add another expense


    # View Expenses & Balance
    elif choice == '2':
        print("\n----- View Expenses & Balance -----")
        net_worth = sum(accounts.values())
        total_spent = 0
        
        if len(expenses) == 0:
            print("You haven't added any expenses yet!")
        else:
            for expense in expenses:
                print(f"- {expense['item']}: P{expense['cost']:,.2f}")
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
            print("1. Cash")
            print("2. Bank")
            print("3. E-wallet")
            print("4. Exit")
            
            acc_choice = input("Select an option (1-4): ")
            
            if acc_choice in ['1', '2', '3']:
                if acc_choice == '1': selected_acc = "Cash"
                elif acc_choice == '2': selected_acc = "Bank"
                elif acc_choice == '3': selected_acc = "E-wallet"
                
                while True:
                    try:
                        amount = float(input(f"How much are you adding to {selected_acc}? P"))
                        accounts[selected_acc] += amount
                        print(f"Success! Added P{amount:,.2f} to {selected_acc}.")
                        break
                    except ValueError:
                        print("Invalid input. Please enter a valid number.")
            
            elif acc_choice == '4':
                break
            else:
                print("Invalid input. Please type 1, 2, 3, or 4.")

    elif choice == '4':
        print("\nSaving your data...")
        # Save expenses to a JSON file
        data_to_save = {
            'saved_expenses': expenses,
            'saved_accounts': accounts
        }
        with open(r"C:\Users\Admin\Desktop\Coding\ExpenseTracker\budget_data.json", "w") as f:
            json.dump(data_to_save, f)
        print("\nData saved successfully!")
        print("\nExiting the tracker. Goodbye!")
        break # This stops the loop and ends the program
    else:
        print("\nInvalid input. Please type 1, 2, or 3.")