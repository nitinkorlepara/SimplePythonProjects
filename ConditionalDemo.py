print("Simple calculator")

while True:
    do_process = input(
        "Do you want to perform a calculation? (yes/no): "
    ).strip().lower()
    if do_process in ("yes", "no"):
        break
    print("Please enter 'yes' or 'no'.")

if do_process == "no":
    print("Calculation cancelled.")
else:
    while True:
        try:
            num1 = float(input("Enter the first number: "))
            num2 = float(input("Enter the second number: "))
            break
        except ValueError:
            print("Please enter valid numbers.")

    operation = input("Enter the operation (+, -, *, /): ").strip()
    if operation == "+":
        result = num1 + num2
    elif operation == "-":
        result = num1 - num2
    elif operation == "*":
        result = num1 * num2
    elif operation == "/":
        if num2 != 0:
            result = num1 / num2
        else:
            result = "Error: Division by zero"
    else:
        result = "Error: Invalid operation"

    print(f"The result is: {result}")



