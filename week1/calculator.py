def calculator():
    memory = 0
    command = ''
    while True:
        print(f"Memory: {memory}")
        if command not in ["2", "4"]:
            value_a = input("Enter the first number: ")
        elif command == "2":
            value_a = result
        operator = input("Enter an operator (+, -, *, /): ")
        value_b = input("Enter the second number: ")

        if validate(value_a, "num") and validate(value_b, "num") and validate(operator, "oper"):
            if operator == "+":
                result = float(value_a) + float(value_b)
            elif operator == "-":
                result = float(value_a) - float(value_b)
            elif operator == "*":
                result = float(value_a) * float(value_b)
            elif operator == "/":
                result = float(value_a) / float(value_b)
            else:
                result = "Invalid operator"
        else:
            print("The input is invalid. Please try again.")
            continue

        if result % 1  == 0:
            result = int(result)
        print("Result:", result)

        command = input(f'''What do you want to do?
    1. New calculation
    2. Use the result ({result}) for next operation
    3. Store the result ({result}) in memory
    4. Recall value ({memory}) from memory to use in a new calculation
    5. Quit \nEnter your choice(1-5): ''')

        if command == "3":
            memory = result
        elif command == "4":
            value_a = memory
        elif command == "5":
            print("See you later!")
            return



def validate(value, type):
    if type == "num":
        try:
            float(value)
            return True
        except ValueError:
            return False
    elif type == "oper":
        return value in ["+", "-", "*", "/", "%", "**", "//"]
    
if __name__ == "__main__":
    calculator()