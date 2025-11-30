# Write a program to get the Roll No. of a student and marks obtained
# in three subject Programming Fundamentals, Introduction to Computing and
# Computer Graphics. Calculate the Total and Average. Each subject has a 
# maximum of 100 marks.

# getting roll number
roll_no = input("Enter Roll No: ")

# getting marks of three subjects
pf = float(input("Enter marks in Programming Fundamentals: "))
ic = float(input("Enter marks in Introduction to Computing: "))
cg = float(input("Enter marks in Computer Graphics: "))

# calculating total and average
total = pf + ic + cg
average = total / 3

# printing results
print("\nRoll No:", roll_no)
print("Total Marks:", total)
print("Average Marks:", average)


