# Program to check pass status and distinction

m1 = int(input("Enter marks of Subject 1: "))
m2 = int(input("Enter marks of Subject 2: "))
m3 = int(input("Enter marks of Subject 3: "))

passed_all = (m1 >= 40) and (m2 >= 40) and (m3 >= 40)
average = (m1 + m2 + m3) / 3

# Checking results
if passed_all:
    print("Student has passed all subjects.")
    
    if average >= 75:
        print("Student qualifies for Distinction.")
    else:
        print("Student does not qualify for Distinction.")
else:
    print("Student has failed in one or more subjects.")
