total_second=float(input("Enter the total seconds:"))

hours=total_second//3600
remain=total_second%3600

min=remain//60
sec=remain%60

print("Hours:",hours)
print("Minutes:",min)
print("Seconds:",sec)