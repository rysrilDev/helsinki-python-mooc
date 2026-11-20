if True:
    name = input("Whom should I sign this to: ")
    save = input("Where shall I save it: ")
else:
    name = "Ada"
    save = "inscription.txt"

with open(save, "w") as file:
    file.write(f"Hi {name}, we hope you enjoy learning Python with us! Best, Mooc.fi Team")

# Write your solution here
