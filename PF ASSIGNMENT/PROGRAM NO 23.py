	# Write a program to input the radius of a circle and calculate area & circumstance of the circle.
		# Formula for Area of a circle = πR^2
		# Formula for Circumference of a circle = 2πR

# Input radius of the circle
R = float(input("Enter radius of the circle: "))

# Constant value of pi
PI = 3.1417

# Calculate area and circumference
area = PI * R**2
circumference = 2 * PI * R

# Print the results
print("Area of the circle:", area)
print("Circumference of the circle:", circumference)


