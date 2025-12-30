def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")

def main():
    print("Welcome to Simple Calculator!")
    num1 = get_number("Enter first number: ")
    num2 = get_number("Enter second number: ")

    print("Choose operation:")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")

    choice = input("Enter choice (1/2/3/4): ")

    if choice == "1":
        result = num1 + num2
    elif choice == "2":
        result = num1 - num2
    elif choice == "3":
        result = num1 * num2
    elif choice == "4":
        if num2 != 0:
            result = num1 / num2
        else:
            print("Cannot divide by zero.")
            return
    else:
        print("Invalid choice.")
        return

    print(f"Result: {result}")

if __name__ == "__main__":
    main()
