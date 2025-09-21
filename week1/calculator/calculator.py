def calculator():
    """
    Main calculator function with memory operations.
    Handles basic arithmetic operations and provides memory functionality.
    """
    memory = 0  # Initialize memory storage
    command = ''  # Track user's last menu choice
    
    while True:
        # Display current memory value for user reference
        print(f"Memory: {memory}")
        
        # Get first number based on user's previous choice
        if command not in ["2", "4"]:
            # New calculation - ask for first number
            value_a = input("Enter the first number: ")
        elif command == "2":
            # Use previous result as first number
            value_a = result
        # Note: For command "4", value_a remains as memory value from previous iteration
        
        # Get operator and second number
        operator = input("Enter an operator (+, -, *, /): ")
        value_b = input("Enter the second number: ")

        # Validate all inputs before proceeding
        if validate(value_a, "num") and validate(value_b, "num") and validate(operator, "oper"):
            # Perform calculation based on operator
            if operator == "+":
                result = float(value_a) + float(value_b)
            elif operator == "-":
                result = float(value_a) - float(value_b)
            elif operator == "*":
                result = float(value_a) * float(value_b)
            elif operator == "/":
                # Check for division by zero
                if float(value_b) == 0:
                    print("Error: Cannot divide by zero!")
                    continue  # Restart the loop
                result = float(value_a) / float(value_b)
        else:
            print("The input is invalid. Please try again.")
            continue  # Restart the loop with fresh inputs

        # Convert to integer if result is a whole number (cleaner display)
        if result % 1 == 0:
            result = int(result)
        print("Result:", result)

        # Present menu options to user
        command = input(f'''What do you want to do?
    1. New calculation
    2. Use the result ({result}) for next operation
    3. Store the result ({result}) in memory
    4. Recall value ({memory}) from memory to use in a new calculation
    5. Quit \nEnter your choice(1-5): ''')

        # Handle user's menu choice
        if command == "3":
            memory = result  # Store current result in memory
        elif command == "4":
            value_a = memory  # Set up memory value for next iteration
        elif command == "5":
            print("See you later!")
            return  # Exit the program


def validate(value, type):
    """
    Validates user input for numbers and operators.
    
    Args:
        value (str): The input value to validate
        type (str): Type of validation - "num" for numbers, "oper" for operators
    
    Returns:
        bool: True if valid, False otherwise
    """
    if type == "num":
        try:
            float(value)  # Attempt to convert to float
            return True
        except ValueError:
            return False  # Not a valid number
    elif type == "oper":
        # Check if operator is in allowed list
        return value in ["+", "-", "*", "/"]

# Run calculator only if this script is executed directly (not imported)
if __name__ == "__main__":
    calculator()