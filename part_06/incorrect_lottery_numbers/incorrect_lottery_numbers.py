
def filter_incorrect():
    with open("lottery_numbers.csv", "r") as numbers_file:
        with open("correct_numbers.csv", "w") as correct_file:

            for line in numbers_file:
                valid = True
                all_numbers = []

                parts = line.strip().split(";")

                if len(parts) != 2:
                    continue

                week = parts[0].split()
                numbers = parts[1].split(",")

                if len(week) != 2 or week[0] != "week":
                    continue

                try:
                    int(week[1])
                except ValueError:
                    continue

                if len(numbers) != 7:
                    continue

                for number in numbers:
                    try:
                        number = int(number)
                    except ValueError:
                        valid = False
                        break

                    if number < 1 or number > 39:
                        valid = False
                        break

                    if number in all_numbers:
                        valid = False
                        break

                    all_numbers.append(number)

                if valid:
                    correct_file.write(line)


if __name__ == "__main__":
    filter_incorrect()
