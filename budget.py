#Temporary Storage
expenses = []

# Main menu loop
while True:
    print("\n----- Personal Expense Tracker -----")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Exit")

    # User choice
    choice = input('Please choose an option (1-3): ')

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

            new_expense = {'item': item_name,'cost': item_cost}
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


    # View Expenses
    elif choice == '2':
        print("\n----- View Expenses -----")
        if not expenses:
            print("\nNo expenses to display.")
        else:
            total_cost = 0.0

            for expense in expenses:
                print(f"{expense['item']} - ₱{expense['cost']: ,.2f}")

                #Running Total
                total_cost += float(expense['cost'])

            print(f"\n{'-' * 30}")
            print(f"\nTotal Expenses: ₱{total_cost: ,.2f}")

    elif choice == '3':
        print("\nExiting the tracker. Goodbye!")
        break # This stops the loop and ends the program
    else:
        print("\nInvalid input. Please type 1, 2, or 3.")