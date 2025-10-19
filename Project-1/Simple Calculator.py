#!/usr/bin/env python3

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

def parse_input(user_input):
    user_input = user_input.strip()
    operators = ['+', '-', '×', '*', '÷', '/']
    operator = None
    operator_pos = -1
    for i in range(1, len(user_input)):
        if user_input[i] in operators:
            operator = user_input[i]
            operator_pos = i
            break
    if operator_pos == -1:
        return None
    num1_str = user_input[:operator_pos].strip()
    num2_str = user_input[operator_pos + 1:].strip()
    try:
        num1 = float(num1_str)
        num2 = float(num2_str)
    except ValueError:
        return None
    if operator == '*':
        operator = '×'
    elif operator == '/':
        operator = '÷'
    return (num1, operator, num2)

def calculate(num1, operator, num2):
    operations = {'+': add, '-': subtract, '×': multiply, '÷': divide}
    if operator not in operations:
        raise ValueError(f"Invalid operator: {operator}")
    return operations[operator](num1, num2)

def display_menu():
    print("\n" + "="*50)
    print("         COMMAND-LINE CALCULATOR")
    print("="*50)
    print("\nSupported operations: +, -, ×, ÷")
    print("\nCommands:")
    print("  - Enter calculation (e.g., 5 + 3 or 10÷2)")
    print("  - Type 'clear' to clear history")
    print("  - Type 'exit' or 'quit' to exit\n")
    print("="*50)

def main():
    display_menu()
    history = []
    while True:
        try:
            user_input = input("\nEnter calculation: ").strip().lower()
            if user_input in ['exit', 'quit', 'q']:
                print("\nThank you for using the calculator. Goodbye!")
                break
            if user_input == 'clear':
                history.clear()
                print("\nHistory cleared!")
                display_menu()
                continue
            if not user_input:
                print("Please enter a calculation.")
                continue
            parsed = parse_input(user_input)
            if parsed is None:
                print("❌ Invalid input! Use format: number operator number")
                continue
            num1, operator, num2 = parsed
            try:
                result = calculate(num1, operator, num2)
                calculation = f"{num1} {operator} {num2} = {result}"
                print(f"\n✓ Result: {calculation}")
                history.append(calculation)
            except ValueError as e:
                print(f"❌ Error: {e}")
        except KeyboardInterrupt:
            print("\n\nCalculator interrupted. Goodbye!")
            break
        except Exception as e:
            print(f"❌ An unexpected error occurred: {e}")
    if history:
        print("\n" + "="*50)
        print("CALCULATION HISTORY:")
        print("="*50)
        for calc in history:
            print(f"  {calc}")
        print("="*50)

if __name__ == "__main__":
    main()