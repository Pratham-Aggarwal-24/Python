# Program to check loan eligibility using Boolean expressions

age = int(input("Enter age: "))
income = int(input("Enter monthly income: "))

eligible_age = (age >= 21) and (age <= 60)
eligible_income = income >= 25000

# Boolean expression using logical operators
loan_eligible = eligible_age and eligible_income

# Result
if loan_eligible:
    print("Applicant is eligible for loan.")
else:
    print("Applicant is not eligible for loan.")
