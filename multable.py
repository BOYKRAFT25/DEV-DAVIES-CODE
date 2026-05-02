
while True:
    num_str = input("Enter a given num: ")
    try:
        num = int(num_str)
        break
    except ValueError:
        print("Invalid input. Please enter an integer.")

print(f"Table of {num}")
for table in [num]:                       
    for i in range(1, 11):                 
        print(f"{table} x {i} = {table * i}")

