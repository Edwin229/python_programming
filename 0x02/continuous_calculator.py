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

# Accept the user choice
while True:
    print("----MENU OF OPERATION----")
    for i, operation in enumerate(operations, start=1):
        print(f"{i}. {operation}")

# Using break to exit the loop When the user chooses quit and continue to skip back the menu when the user ente invalid menu choice
while True:
   menu_choice = input("Enter your choice (1-8): ").strip()
while True:
 if menu_choice not in["1", "2", "3", "4", "5", "6", "7", "8"]:
   print (" invalid choice, please select 1-8.")
   continue
 if menu_choice == "8":
   print("Exiting the calculator. Goodbye!")
   break
 # validate the user input for two numbers.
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
    continue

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
    continue

# using if,elif, else to route the correct operation based on the menu_choice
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

# continue to the opeation after displaying the result
input("press enter to return to menu...")
