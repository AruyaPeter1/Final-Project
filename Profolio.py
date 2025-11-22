# Simple Calculator Program

print("Welcome to the Simple Calculator!")

run_again = "yes"

while run_again.lower() == "yes":
    
    num1 = float(input("\nEnter the first number: "))
    num2 = float(input("Enter the second number: "))

    print("\nChoose an operation:")
    print("Add")
    print("Subtract")
    print("Multiply")
    print("Divide")

    operation = input("Enter your choice: ")

    if operation == "Add":
        result = num1 + num2
        print("Result:", result)

    elif operation == "Subtract":
        result = num1 - num2
        print("Result:", result)

    elif operation == "Multiply":
        result = num1 * num2
        print("Result:", result)

    elif operation == "Divide":
        if num2 == 0:
            print("Error: You cannot divide by zero.")
        else:
            result = num1 / num2
            print("Result:", result)

    else:
        print("Invalid operation entered.")

    run_again = input("\nDo you want to make another calculation? (yes/no): ")

print("\nThanks for using the calculator!")
