# Program to demonstrate list operations

# Creation of list
numbers = [10, 5, 20, 15, 30]
print("Original List:", numbers)

# Access an element
print("Element at index 2:", numbers[2])

# Update an element
numbers[1] = 25
print("After updating index 1:", numbers)

# Delete an element
del numbers[3]
print("After deleting element at index 3:", numbers)

# Sort the list
numbers.sort()
print("Sorted List:", numbers)

# Search an element
search = int(input("Enter element to search: "))
if search in numbers:
    print("Element found in the list.")
else:
    print("Element not found in the list.")
