Project: CODE QUALITY REVIEW
Introduction: This document review original calculator.py and robust_calculator.py files to identify the PEP8 and readabilty violations. It explains the problems found and shows the before-and-after corrections made to improve code quality and readability.

# Section A: calculator.py
1. Incorrect comment capitalization
Before:
#perform the basic arithmetic operation
After:
#Perform the basic arithmetic operations
Explanation: 
Comments should be clear and consistently written. Capitalizing the first word improves readability. 
PEP8 recommends using complete sentences for comments.

2. Incorrect comment description
Before:
#print the result of the arithmetic operation
After:
#Display the results of the arithmetic operations
Explanation: The improved comment describes the purpose of the section more clearly.

3. Inconsistent spacing in print statements
Before:
print("The result of addition is: ", addition_result)
After:
print("The result of addition is:", addition_result)
Explanation: 
Removing the unnecessary space before the closing quotation mark makes the output formatting cleaner and more consistent.

4. No protection against division by zero
Before:
division_result = first_number / second_number
After:
if second_number != ZERO:
return "Error: floor division by zero is not allowed."
return first_number / second_number
Explaination:
The original code does not check whether the second number is zero before division.
This can cause a ZeroDivisionError.

5. Lack of input validation
Before:
first_number = float(input("Enter the first number: "))
second_number = float(input("Enter the second number: "))
After:
try:
    first_number = float(input("Enter the first number: "))
    second_number = float(input("Enter the second number: "))
    except ValueError:
        print("Invalid input! please enter valid number")
Explanation: The original code does not handle invalid user input. Entering text instead of a number causes the program to crash.


# Section B: robust_calculator.py
1. Incorrect of Indentation
promblem:
The original code used inconsistance indentation, one line space for the if statement.
Before:
if second_number != 0:
 floor_divistion = first_number // second_number
 results_list.append(floor_divistion)
After:
if division is not None:
    results_list.append(division)
    print("Division:", round(division, DECIMAL_PLACES))
Explaination: 
using PEP8 recommended four space four space per indentation level, 
it help the reader understand what write in your code.

2. using magic numbers
problem:
The original code used numeric values directly instead of giving frequently 
used values meaningful names.
Before:
print("Floor Division:", round(floor_divistion, 2))
after:
 print("Maximum result:", round(
        max(results_list), DECIMAL_PLACES
    ))
Explaination:
PEP8 recommended you should not use magic numbers instead extract the magic number 
into a constants at the top of your file, using UPPER_SNAKE_CASE

3. Maximum Line Length — 79 characters
problem: 
The original code one line as a long chain
Before:
if isinstance(first_number, (int,float)) and isinstance(second_number, (int,float)):
After:
if (
    isinstance(first_input, (int, float)) 
    and isinstance(second_input, (int, float))
)
Explaination:
PEP8 recommended that No line should exceed 79 characters. Break long lines using parentheses

4. Missing space around the operator
problem:
The isinstance() does not have space after the comma
Before:
if isinstance(first_number, (int,float)) and isinstance(second_number, (int,float))
After:
if (
    isinstance(first_input, (int, float)) 
    and isinstance(second_input, (int, float))
)
Explainationa:
PEP8 recommeded that the should be space around the comma and operator.

5. Lack of input validation
Before:
first_number = float(input("Enter the first number: "))
second_number = float(input("Enter the second number: "))
After:
try:
    first_number = float(input("Enter the first number: "))
    second_number = float(input("Enter the second number: "))
    except ValueError:
        print("Invalid input! please enter valid number")
Explanation: The original code does not handle invalid user input. Entering text instead of a number causes the program to crash.

