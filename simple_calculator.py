# simple_calculator.py

print("Welcome to the Simple Calculator!")

# Get user input
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

# Display options
print("\nChoose an operation:")
print("1. Addition (+)")
print("2. Subtraction (-)")
print("3. Multiplication (*)")
print("4. Division (/)")

choice = input("Enter your choice (1/2/3/4): ")

# Perform calculation
if choice == '1':
    result = num1 + num2
    print(f"The sum of {num1} + {num2} = {result}")

elif choice == '2':
    result = num1 - num2
    print(f"The subtraction of {num1} - {num2} = {result}")

elif choice == '3':
    result = num1 * num2
    print(f"The multiplication of {num1} * {num2} = {result}")

elif choice == '4':
    if num2 != 0:
        result = num1 / num2
        print(f"The division of {num1} / {num2} = {result}")
    else:
        print("Error: Cannot divide by zero!")

else:
    print("Invalid choice! Please restart and try again.")
