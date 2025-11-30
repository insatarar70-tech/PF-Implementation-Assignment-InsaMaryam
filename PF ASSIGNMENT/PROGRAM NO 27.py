# Write a program to input time in hours, minutes and seconds. Convert time into seconds and print the result on
#  screen.

# Input time
hours = int(input("Enter hours: "))
minutes = int(input("Enter minutes: "))
seconds = int(input("Enter seconds: "))

# Convert everything into seconds
total_seconds = hours * 3600 + minutes * 60 + seconds

# Print result
print("Total time in seconds:", total_seconds)
