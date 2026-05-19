# Initialize the accumulator variable to 0
total_spent = 0.0

print("--- Expense Tracker ---")
print("Enter your expenses one by one. Type 'exit' when you are done.\n")

while True:
    # Get input from the user
    user_input = input("Enter expense amount (or 'exit'): ").strip()
    
    # Check if the user wants to stop
    if user_input.lower() == 'exit':
        break
    
    try:
        # Convert the input string to a float for decimal support (e.g., 10.50)
        expense = float(user_input)
        
        # The Accumulator: Add the new expense to the existing total
        total_spent = total_spent + expense
        
    except ValueError:
        # Handle cases where the user inputs text that isn't 'exit'
        print("Invalid input. Please enter a valid number or 'exit'.")

# Display the final results
print("\n-----------------------")
print(f"Total Spent: {total_spent:.2f}")
print("-----------------------")