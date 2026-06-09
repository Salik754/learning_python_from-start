principal_amount = float(input("Enter the principal amount: "))
annual_interest_rate = float(input("Enter the annual interest rate (in %): "))
time_period_years = float(input("Enter the time period in years: "))
simple_interest = principal_amount * annual_interest_rate * time_period_years / 100
print(f"The simple interest is : {simple_interest}")