
# Calculates number of months required to save for a house down payment

# Inputs
annual_salary = float(input("Enter your annual salary: "))
portion_saved = float(input("Enter the percent of your salary to save, as a decimal: "))
total_cost = float(input("Enter the cost of your dream home: "))

# Constants
portion_down_payment = 0.25
annual_return = 0.04

# Initial values
current_savings = 0
monthly_salary = annual_salary / 12
monthly_return_rate = annual_return / 12
months = 0
down_payment = total_cost * portion_down_payment

# Loop until savings reach down payment
while current_savings < down_payment:
    # Investment return
    current_savings += current_savings * monthly_return_rate
    
    # Monthly saving
    current_savings += monthly_salary * portion_saved
    
    months += 1

print("Number of months:", months)