
passes = 0
failures = 0

while True:
    result = int(input("Enter result (1=pass, 2=fail, -1 to stop): "))
    
    if result == -1:
        break
    elif result == 1:
        passes += 1
    elif result == 2:
        failures += 1
    else:
        print("Invalid input. Enter 1 or 2 only.")

print("Passes:", passes)
print("Failures:", failures)