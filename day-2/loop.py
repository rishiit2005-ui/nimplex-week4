number = 1
while True:  
    if number > 100:
        break
    if number % 2 != 0:
        number += 1
        continue 
    print(f"Even  number: {number}")
    number += 1