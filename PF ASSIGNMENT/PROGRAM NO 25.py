	# Write a program to input the values of three sides of a triangle and calculate its area using the formula:
	# Area = √(s(s-a)(s-b)(s-c))  		where s = (a+b+c)/2

import math  # Import math module for square root

# Input sides of the triangle
a = float(input("Enter side a: "))
b = float(input("Enter side b: "))
c = float(input("Enter side c: "))

# Calculate semi-perimeter
s = (a + b + c) / 2

# Calculate area using Heron's formula
area = math.sqrt(s * (s - a) * (s - b) * (s - c))

# Print the area
print("Area of the triangle:", area)


