# Program to demonstrate arithmetic operations and operator precedence

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

# Using assignment statements
result = a + b * 2
print("Result of a + b * 2 =", result)

result = (a + b) * 2
print("Result of (a + b) * 2 =", result)

result = a - b / 2
print("Result of a - b / 2 =", result)

result = (a - b) / 2
print("Result of (a - b) / 2 =", result)

result = a ** 2 + b
print("Result of a ** 2 + b =", result)
