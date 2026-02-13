# Define a function named factorial that takes one parameter n
def factorial(n):
    # Check if the number is negative
    if n < 0:
        # Return a message if factorial is not defined
        return "Factorial is not defined for negative numbers."

    # Initialize result variable to 1 (factorial starts multiplying from 1)
    result = 1

    # Loop from 1 to n (inclusive)
    for i in range(1, n + 1):
        # Multiply result by the current value of i
        result *= i

    # Return the final calculated factorial value
    return result


# Store a sample number in the variable 'number'
number = int(input("Enter a number: "))

# Call the factorial function with 'number' and print the result
print(f"The factorial of {number} is {factorial(number)}")
