"""
Project Name: clean_calculator
Description: Taking my existing calculator.py and robust_calculator.py from earlier days
and perform a full code quality audit and rewrite following PEP 8 and readability principles.
"""
# Rewriting calculator.py
print("Rewriting calculator.py")
# name a constant
ZERO = 0

def get_user_input():
    # Collect two numbers from the user.
    try:
        first_number = float(input("Enter the first number: "))
        second_number = float(input("Enter the second number: "))
    except ValueError:
        print("Invalid input! please enter valid number")
        return get_user_input()
    return first_number, second_number

first_number, second_number = get_user_input()


def add_numbers(first_number, second_number):
    # Return the sum of two numbers.
    return first_number + second_number


def subtract_numbers(first_number, second_number):
    # Return the difference of two numbers.
    return first_number - second_number


def multiply_numbers(first_number, second_number):
    # Return the product of two numbers.
    return first_number * second_number


def divide_numbers(first_number, second_number):
    # Return the division of two numbers.
    if second_number == ZERO:
        return "Error: floor division by zero is not allowed."
    return first_number / second_number


def floor_divide_numbers(first_number, second_number):
    #Return the floor division of two numbers.
    if second_number == ZERO:
        return "Error: floor division by zero is not allowed."
    return first_number // second_number 


def modulus_numbers(first_number, second_number):
    # Return the modulus of two numbers.
    if second_number == ZERO:
        return "Error: Modulus by zero is not allowed."
    return first_number % second_number


def exponentiate_numbers(first_number, second_number):
    # Return the exponentiation of two numbers.
    return first_number ** second_number


# print the result of the arithmetic operation
print(
    f"The result of addition is: "
    f"{add_numbers(first_number, second_number)}"    
)


print(
    f"The result of subtraction is: "
    f"{subtract_numbers(first_number, second_number)}"
)

print(
    f"The result of multiplication is: "
    f"{multiply_numbers(first_number, second_number)}"
)

print(
    f"The result of division is: "
    f"{divide_numbers(first_number, second_number)}"
)

print(
    f"The result of floor division is: "
    f"{floor_divide_numbers(first_number, second_number)}"
)

print(
    f"The result of modulus is: "
    f"{modulus_numbers(first_number, second_number)}"
)

print(
    f"The result of exponentiation is: "
    f"{exponentiate_numbers(first_number, second_number)}"
)


# Rewriting robust_calculator.py
print()
print("Rewriting robust_calculator.py")
# Name a constant
ZERO = 0
DECIMAL_PLACES= 2

def get_user_input():
    # collect two number form the user.
    first_input = input("Enter the first number: ")
    second_input = input("Enter the second number: ")
    return first_input, second_input 


def display_input_type(first_input, second_input):
    # Displaying the data type before casting
    print()
    print("----DATA TYPE BEFORE CASTING----")
    print("first input type:", type(first_input))
    print("second input type:", type(second_input))


def convert_input(first_input, second_input):
    # Convert the two input into float
    try:
        first_number = float(first_input)
        second_number = float(second_input)

    except ValueError:
        print("Invalid input! please enter the valid number")    
        return None, None
    
    return first_number, second_number 


def check_numeric_value(first_input, second_input):
    # check whether both are numeric value
    return (
    isinstance(first_input, (int, float)) 
    and isinstance(second_input, (int, float))
)


def display_input(first_input, second_input):
    # Dispalying the data type after casting
    print()
    print("----DATA TYPE AFTER CASTING----")
    print("first input type:", type(first_input))
    print("second input type:", type(second_input))


def addition_number(first_input, second_input):
    # Return addition of two numbers
    return first_input + second_input


def subtraction_number(first_input, second_input):
    # Return subtraction of two number
    return first_input - second_input


def multiplication_number(first_input, second_input):
    # Return multiplication of two numbers
    return first_input * second_input


def division_number(first_input, second_input):
    # Return division of two number
    if second_input == ZERO:
        return None
    return first_input / second_input


def floor_division_number(first_input, second_input):
    # Return floor division of two numbers
    if second_input == ZERO:
        return None
    return first_input // second_input 


def modulus_number( first_input, second_input):
    # Return the modulus of two numbers
    if second_input == ZERO:
        return None
    return first_input % second_input


def exponentiate_number(first_input, second_input):
    # Return the exponentiation of two numbers
    return first_input ** second_input 


def perform_arithmetic_operations(first_input, second_input):
    # Perform the arithmetic opration and display the result
    print()
    results_list = []

    # Display arithmetic operation
    print("----ARITHMETIC OPERATION----")


    # Addition
    addition = addition_number(first_input, second_input)
    results_list.append(addition)
    print("Addition:", round(addition, DECIMAL_PLACES))

    # Subtraction
    subtraction = subtraction_number(first_input, second_input)
    results_list.append(subtraction)
    print("Subtraction:", round(subtraction, DECIMAL_PLACES))

    # Multiplication
    multiplication = multiplication_number(
        first_input,
        second_input
    )
    results_list.append(multiplication)
    print("Multiplication:", round(multiplication, DECIMAL_PLACES))

    # Division
    division = division_number(first_input, second_input)

    if division is not None:
        results_list.append(division)
        print("Division:", round(division, DECIMAL_PLACES))
    else:
        print("Division: Error! Cannot divide by zero.")

    # Floor Division
    floor_division = floor_division_number(
        first_input,
        second_input
    )

    if floor_division is not None:
        results_list.append(floor_division)
        print("Floor Division:", round(
        floor_division, DECIMAL_PLACES 
        ))
    else:
        print("Floor Division: Error! Cannot divide by zero.")

    # Modulus
    modulus = modulus_number(first_input, second_input)
    if modulus is not None:
        results_list.append(modulus)
        print("Modulus:", round(modulus, DECIMAL_PLACES))
    else:
        print("Modulus: Error! Cannot divide by zero.")

    # Exponentiation
    try:
        exponentiation = exponentiate_number(
            first_input,
            second_input
        )
        results_list.append(exponentiation)
        print("Exponentiation:", round(
            exponentiation, DECIMAL_PLACES
        ))

    except OverflowError:
        print("Exponentiation: Result is too large!")

    # Display Calculation Summary
    print()
    print("---- CALCULATION SUMMARY ----")
    print("Total valid results:", len(results_list))
    print("Sum of the results:", round(
        sum(results_list), DECIMAL_PLACES
    ))
    print("Maximum result:", round(
        max(results_list), DECIMAL_PLACES
    ))
    print("Minimum result:", round(
        min(results_list), DECIMAL_PLACES
    ))



if __name__ == "__main__":
    add_numbers(first_number, second_number)
    subtract_numbers(first_number, second_number)
    multiply_numbers(first_number, second_number)
    divide_numbers(first_number, second_number)
    floor_divide_numbers(first_number, second_number)
    modulus_numbers(first_number, second_number)
    exponentiate_numbers(first_number, second_number)


if __name__ == "__main__":
    first_input, second_input = get_user_input()
    display_input_type(first_input, second_input)
    first_input, second_input = convert_input(
    first_input, second_input
    )
    if first_input is not None and second_input is not None:
        if check_numeric_value(first_input, second_input):
            display_input(first_input, second_input)

        perform_arithmetic_operations(
            first_input, second_input
        )