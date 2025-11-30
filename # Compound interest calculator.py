# Compound interest calculator
# Compound interest can be calculated by principal, rate and time

principal = 0
time = 0
rate = 0

while True:
    principal = float(input("Enter principal amount:"))
    if principal < 0:
        print("principal can not be less than zero")
    else:
        break

while True:
    rate = float(input("Enter interest rate:"))
    if rate < 0:
        print("interest rate can not be less than zero")
    else:
        break

while True:
    time = float(input("Enter the number of years:"))
    if time < 0:
        print("time can not be a negative value")
    else:
        break

total = principal * pow((1 + rate / 100), time)
print(f'balance after {time} year/s: £{total:.2f}')