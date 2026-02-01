# Program to count uppercase, lowercase, digits, and alphabets

line = input("Enter a line: ")

upper = 0
lower = 0
digits = 0
alphabets = 0

for ch in line:
    if ch.isupper():
        upper += 1
        alphabets += 1
    elif ch.islower():
        lower += 1
        alphabets += 1
    elif ch.isdigit():
        digits += 1

print("Number of Uppercase letters:", upper)
print("Number of Lowercase letters:", lower)
print("Number of Digits:", digits)
print("Number of Alphabets:", alphabets)
