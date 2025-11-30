# Write a program to test whether a given integer is odd or even using simple 'if' structure.

# Input an integer
num = int(input("Enter an integer: "))

# Check if number is even
if num % 2 == 0:
    print(num, "is even")

# If number is not even, it is odd
if num % 2 != 0:
    print(num, "is odd")
