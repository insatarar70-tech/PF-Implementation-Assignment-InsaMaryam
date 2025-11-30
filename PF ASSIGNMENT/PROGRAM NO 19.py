# Write a program to assign your age in a variable and find the age in months and days.

# Assign age in years
age_years = int(input("Enter your age in years: "))

# Calculate age in months and days
age_months = age_years * 12
age_days = age_years * 365  # ignoring leap years for simplicity

print("Your age in months:", age_months)
print("Your age in days:", age_days)
