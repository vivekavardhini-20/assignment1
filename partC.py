# Uses bisection search to find best savings rate

annual_salary = float(input("Enter the starting salary: "))

# Constants
total_cost = 1000000
portion_down_payment = 0.25
annual_return = 0.04
semi_annual_raise = 0.07
months = 36
tolerance = 100

down_payment = total_cost * portion_down_payment

# Bisection search setup
low = 0
high = 10000
steps = 0
best_rate = None

# First check if it's possible even saving 100%
current_savings = 0
monthly_salary = annual_salary / 12

for month in range(1, months + 1):
    current_savings += current_savings * (annual_return / 12)
    current_savings += monthly_salary
    if month % 6 == 0:
        monthly_salary += monthly_salary * semi_annual_raise

if current_savings < down_payment:
    print("It is not possible to pay the down payment in three years.")
else:
    while low <= high:
        steps += 1
        mid = (low + high) // 2
        rate = mid / 10000

        # Reset values for simulation
        current_savings = 0
        monthly_salary = annual_salary / 12

        for month in range(1, months + 1):
            current_savings += current_savings * (annual_return / 12)
            current_savings += monthly_salary * rate
            if month % 6 == 0:
                monthly_salary += monthly_salary * semi_annual_raise

        if abs(current_savings - down_payment) <= tolerance:
            best_rate = rate
            break
        elif current_savings < down_payment:
            low = mid + 1
        else:
            high = mid - 1

    print("Best savings rate:", round(best_rate, 4))
    print("Steps in bisection search:", steps)