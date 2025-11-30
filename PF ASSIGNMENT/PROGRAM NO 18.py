	# Write a program to assign values to variables 'vi' and 't' an compute the value of 's' by using the formula:
			# S=vi*t+  1/2  〖at〗^2

vi = float(input("Enter initial velocity (vi): "))
t = float(input("Enter time (t): "))
a = float(input("Enter acceleration (a): "))

s = vi * t + 0.5 * a * t**2
print("Value of s is:", s)


