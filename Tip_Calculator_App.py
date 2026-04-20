bill = float(input("What is the bill? "))
tip = int(input("Percent to tip? ")) / 100
people = int(input("Split amongst? "))
bill_tip = bill * tip
final = bill + bill_tip
person = final / people
print(f"Each will pay {person}")
input()