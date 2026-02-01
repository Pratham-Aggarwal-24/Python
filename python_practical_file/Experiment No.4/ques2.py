# Program to find maximum and minimum in a list

numbers = []

n = int(input("Enter number of elements: "))

for i in range(n):
    num = int(input("Enter element: "))
    numbers.append(num)

print("List:", numbers)
print("Maximum value:", max(numbers))
print("Minimum value:", min(numbers))
