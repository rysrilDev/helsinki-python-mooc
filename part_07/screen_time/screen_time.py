from datetime import datetime, timedelta

file_name = input("Filename: ")
starting_date = input("Starting date: ")
days = int(input("How many days: "))

date = datetime.strptime(starting_date, "%d.%m.%Y")
start_text = date.strftime("%d.%m.%Y")

print("Please type in screen time in minutes on each day (TV computer mobile):")

lines = []
total = 0

for i in range(days):
    day_text = date.strftime("%d.%m.%Y")
    screen_time = input(f"Screen time {day_text}: ")
    parts = screen_time.split()

    for minutes in parts:
        total += int(minutes)

    lines.append(f"{day_text}: {parts[0]}/{parts[1]}/{parts[2]}")
    last_date = date
    date = date + timedelta(days=1)

end_text = last_date.strftime("%d.%m.%Y")

with open(file_name, "w") as file:
    file.write(f"Time period: {start_text}-{end_text}\n")
    file.write(f"Total minutes: {total}\n")
    file.write(f"Average minutes: {total / days}\n")
    for line in lines:
        file.write(line + "\n")

print(f"Data stored in file {file_name}")