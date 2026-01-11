# Factorial of a Number

# Write a program to print the factorial of a number

# Example:
# Input: 5
# Output: 120

# Input: 10
# Output: 3628800



def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n-1)