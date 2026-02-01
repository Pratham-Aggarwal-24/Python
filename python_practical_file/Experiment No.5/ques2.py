# Program to check if a string is a Heterogram

s = input("Enter a string: ")

# Convert to lowercase and remove spaces
s = s.lower().replace(" ", "")

# Check for repeated characters
if len(s) == len(set(s)):
    print("The given string is a Heterogram.")
else:
    print("The given string is NOT a Heterogram.")
