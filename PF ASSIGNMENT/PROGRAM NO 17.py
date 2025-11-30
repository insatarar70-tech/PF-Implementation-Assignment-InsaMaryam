# Write a program to separate the integral and fractional parts of a 15.58971 real number and print the result on screen.

number = 15.58971

integral = int(number)
fractional = number - integral

print("Integral part:", integral)
print("Fractional part:", fractional)
