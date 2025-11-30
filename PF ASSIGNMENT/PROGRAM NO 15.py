# Write a program to interchange values of two variables.

# Interchange values of two variables
a = int(input("Enter first value: "))
b = int(input("Enter second value: "))

print("Before swapping: a =", a, ", b =", b)

temp = a
a = b
b = temp

print("After swapping: a =", a, ", b =", b)
