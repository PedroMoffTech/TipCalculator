print("Welcome to the tip calculator!")
total_bill = float(input("What was the total bill? $"))
tip_percentage = int(input("How much tip would you like to give? 10, 12, or 15? "))
bill_split = int(input("How many people to split the bill?"))

tip_amount = tip_percentage / 100 * total_bill
amount = total_bill + tip_amount
ind_pay = amount / bill_split
rounded_pay = round(ind_pay, 2)

print(f"Each person should pay: ${rounded_pay}")