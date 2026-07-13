class Calculator:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        try:
            return a / b
        except ZeroDivisionError:
            print(" Cannot divide by zero!")
            return None


# Interactive menu
calc = Calculator()

while True:
    print("\n--- Calculator Menu ---")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == "5":
        print(" Exiting calculator. Goodbye!")
        break

    try:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
    except ValueError:
        print("⚠️ Invalid input! Please enter numbers only.")
        continue

    if choice == "1":
        print(" Result:", calc.add(a, b))
    elif choice == "2":
        print(" Result:", calc.subtract(a, b))
    elif choice == "3":
        print(" Result:", calc.multiply(a, b))
    elif choice == "4":
        result = calc.divide(a, b)
        if result is not None:
            print(" Result:", result)
    else:
        print(" Invalid choice! Please select 1-5.")
