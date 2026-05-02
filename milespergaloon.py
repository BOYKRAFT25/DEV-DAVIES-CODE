

Sentinel-controlled loop using a for loop and break to end on -1

totalmiles = 0.0
totalgallons = 0.0


for _ in range(1000):  
    gallons = float(input("Enter the gallons used (-1 to end): "))
    if gallons == -1:
        break
    miles = float(input("Enter the miles driven: "))
    mpg = miles / gallons
    print("The miles/gallon for this tank was {:.6f}".format(mpg))
    totalmiles += miles
    totalgallons += gallons


if totalgallons > 0:
    overall = totalmiles / total_gallons
    print("The overall average miles/gallon was {:.6f}".format(overall))