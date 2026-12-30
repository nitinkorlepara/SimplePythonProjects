print("A Simple Tax Calculator")
input_income = float(input("Enter your income: "))
if input_income < 0:
    print("Error: Income cannot be negative.")

print("Enter tax percentage (as a number, e.g., 20 for 20%): ")
input_tax_percentage = float(input())

if input_tax_percentage < 0 or input_tax_percentage > 100:
    print("Error: Tax percentage must be between 0 and 100.")

else:
    tax_amount = (input_income * input_tax_percentage) / 100
    print(f"Tax amount for an income of {input_income} at a tax rate of {input_tax_percentage}% is:\n {tax_amount}")