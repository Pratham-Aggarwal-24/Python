# Program to demonstrate string operations

# Create string
str1 = "Hello World"
str2 = "Python"

print("Original String:", str1)

# Slicing
print("Slicing (0 to 5):", str1[0:5])
print("Slicing (6 to end):", str1[6:])

# Concatenation
result = str1 + " " + str2
print("After Concatenation:", result)

# Find
print("Position of 'World':", str1.find("World"))

# Replace
new_string = str1.replace("World", "Python")
print("After Replace:", new_string)
