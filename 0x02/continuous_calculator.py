"""
program that can build a menu-drive calculator that run continuously using a while loop, 
presents operations on each iteration, accepts and validates user input, 
performs the selected operation, and exits cleanly when the user chooses to quit. 
This project integrates loops, conditionals, input validation,
and functions into a single cohesive program.
"""
operations =[
    "Addition (+)",
    "Subtraction (-)",
    "Multiplication (*)",
    "Division (/)",
    "Floor division (//)",
    "Modulus (%)",
    "Exponentiation (**)",
    "Quit"
]

# Display the menu and accept the user's choice
while True:
    print("---- MENU OF OPERATIONS ----")

    for i, operation in enumerate(operations, start=1):
        print(f"{i}. {operation}")

    # Accept the user choice
    menu_choice = input("Enter your choice (1-8): ").strip()

    # Validate the menu choice
    if menu_choice not in ["1", "2", "3", "4", "5", "6", "7", "8"]:
        print("Invalid choice. Please select 1-8.")
        continue

    # Exit the calculator
    if menu_choice == "8":
        print("Exiting the calculator. Goodbye!")
        break

    # Validate the first number
    while True:
        first_number = input("Enter the first number: ")

        if first_number.strip() == "":
            print("Error: The input cannot be empty.")
            continue

        try:
            first_number = float(first_number)
            break

        except ValueError:
            print("Error: Please enter a valid number.")

    # Validate the second number
    while True:
        second_number = input("Enter the second number: ")

        if second_number.strip() == "":
            print("Error: The input cannot be empty.")
            continue

        try:
            second_number = float(second_number)
            break

        except ValueError:
            print("Error: Please enter a valid number.")

    # Perform the selected arithmetic operation
    print()

    if menu_choice == "1":
        result = first_number + second_number
        print("Result:", result)

    elif menu_choice == "2":
        result = first_number - second_number
        print("Result:", result)

    elif menu_choice == "3":
        result = first_number * second_number
        print("Result:", result)

    elif menu_choice == "4":
        if second_number == 0:
            print("Error: Division by zero is not allowed.")
        else:
            result = first_number / second_number
            print("Result:", result)

    elif menu_choice == "5":
        if second_number == 0:
            print("Error: Division by zero is not allowed.")
        else:
            result = first_number // second_number
            print("Result:", result)

    elif menu_choice == "6":
        if second_number == 0:
            print("Error: Division by zero is not allowed.")
        else:
            result = first_number % second_number
            print("Result:", result)

    elif menu_choice == "7":
        result = first_number ** second_number
        print("Result:", result)

    # Return to the menu
    input("Press Enter to return to the menu...")


