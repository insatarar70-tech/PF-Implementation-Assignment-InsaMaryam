# Write a program to find the volume of a cylinder by using 'const' qualifier. The formula to find the volume of a cylinder is:
		# Volume =πR^2 xH     The value of π is 3.1417

# Constant value of PI
PI = 3.1417   # treated as const

# Take input from user
R = float(input("Enter radius of the cylinder: "))
H = float(input("Enter height of the cylinder: "))

# Formula: Volume = π * R^2 * H
volume = PI * (R ** 2) * H

# Print result
print("The volume of the cylinder is:", volume)


