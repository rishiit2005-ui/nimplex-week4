principle=float(input("Enter Principle amount:"))
rate=float(input("Enter the interest rate:"))
time=float(input("Enter time in years:"))

amount=principle*(1+rate/100)**time
interest=amount-principle

print("Compound Interest=",interest)
print("Final amount=",amount)