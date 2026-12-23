from datetime import datetime

day = int(input("Day: "))
month = int(input("Month: "))
year = int(input("Year: "))

born_year = datetime(year, month, day)
new_mil = datetime(1999, 12, 31)

difference = new_mil - born_year

if born_year < new_mil:
    print(f"You were {difference.days} days old on the eve of the new millennium.")
elif born_year == new_mil:
    print(f"Right on time!!")
else:
    print(f"You weren't born yet on the eve of the new millennium.")

# Write your solution here
