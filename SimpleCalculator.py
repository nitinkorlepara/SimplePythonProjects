print("A Simple Calculator")

print("Select operation:")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

choice = input("Enter choice (1/2/3/4): ")

while choice not in ('1', '2', '3', '4'):
    print("Invalid input. Please enter a valid choice.")
    choice = input("Enter choice (1/2/3/4): ")

input1 = float(input("Enter first number: "))
input2 = float(input("Enter second number: "))

if choice == '1':
    result = input1 + input2
    print(f"{input1} + {input2} = {result}")
elif choice == '2':
    result = input1 - input2
    print(f"{input1} - {input2} = {result}")
elif choice == '3':
    result = input1 * input2
    print(f"{input1} * {input2} = {result}")
elif choice == '4':
    if input2 == 0:
        print("Error: Division by zero is not allowed.")
    else:
        result = input1 / input2
        print(f"{input1} / {input2} = {result}")