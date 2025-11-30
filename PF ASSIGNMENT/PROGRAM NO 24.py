# Write a program to input marks of five subjects of a student. Calculate the Total and Average marks. (Each subject has
#  weight of 100 marks).

# Input marks of five subjects
sub1 = float(input("Enter marks of subject 1: "))
sub2 = float(input("Enter marks of subject 2: "))
sub3 = float(input("Enter marks of subject 3: "))
sub4 = float(input("Enter marks of subject 4: "))
sub5 = float(input("Enter marks of subject 5: "))

# Calculate total and average
total = sub1 + sub2 + sub3 + sub4 + sub5
average = total / 5

# Print results
print("\nTotal marks:", total)
print("Average marks:", average)


