
# Interactive Calculator & Unit Converter

def get_number(message):
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("Invalid input! Enter a number.")


while True:
    print("\n===== CALCULATOR & UNIT CONVERTER =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. KM to Miles")
    print("6. Celsius to Fahrenheit")
    print("7. Currency (INR to USD)")
    print("8. Exit")

    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Please enter a valid menu number!")
        continue

    if choice == 8:
        print("Thank you! Program closed.")
        break

    elif choice in [1, 2, 3, 4]:
        a = get_number("Enter first number: ")
        b = get_number("Enter second number: ")

        if choice == 1:
            print("Result:", a + b)
        elif choice == 2:
            print("Result:", a - b)
        elif choice == 3:
            print("Result:", a * b)
        elif choice == 4:
            if b != 0:
                print("Result:", a / b)
            else:
                print("Cannot divide by zero!")

    elif choice == 5:
        km = get_number("Enter kilometers: ")
        print("Miles:", round(km * 0.621371, 2))

    elif choice == 6:
        c = get_number("Enter Celsius: ")
        print("Fahrenheit:", round((c * 9/5) + 32, 2))

    elif choice == 7:
        inr = get_number("Enter amount in INR: ")
        print("USD:", round(inr / 85, 2))
        print("(Using sample exchange rate: 1 USD = 85 INR)")

    else:
        print("Invalid choice! Select 1 to 8.")
