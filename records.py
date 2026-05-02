records.py


names = input("Enter names")
names = [n.strip() for n in names if n.strip()]
if not names:
print("No names provided.")
else:
print(random.choice(names))

int = input(int("Enter names separated by commas: ").split(',')
names = [n.strip() for n in names if n.strip()]
if not names:
print("No names provided.")
else:
print(random.choice(names))