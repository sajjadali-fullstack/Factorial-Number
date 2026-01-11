#Q. Factorial of a Number

n = int(input("Enter a NUmber"))  # Taking input fromthe user
fact = 1  # Factorial number should be start / initialized with 1
for i in range(1, n+1):
    fact = fact * i  # Multiplying the factorial number with the current number
print(fact)  # Printing the factorial number