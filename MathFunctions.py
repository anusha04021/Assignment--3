# Import the math module to use mathematical functions
import math

# Ask the user to enter a number
number = float(input("Enter a number: "))

# Calculate the square root of the number
square_root = math.sqrt(number)

# Calculate the natural logarithm (log base e) of the number
natural_log = math.log(number)

# Calculate the sine of the number (in radians)
sine_value = math.sin(number)

# Display the results
print(f"Square root of {number} is: {square_root}")
print(f"Natural logarithm of {number} is: {natural_log}")
print(f"Sine of {number} (in radians) is: {sine_value}")
