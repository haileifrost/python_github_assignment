import os
print("Testing!")
# Created project folder and file and tested it
month = input("How much money did you make this month?")
# Asked user for input
month = float(month)
salary = month * 12
# Calculated salary based on input
print(f"Your yearly salary is predicted to be ${salary}.")
#Provided output based on input
try:
    month = float(month)
except ValueError:
    print("Provide a numerical number")
    exit()
# Made sure the user inputs a valid number
