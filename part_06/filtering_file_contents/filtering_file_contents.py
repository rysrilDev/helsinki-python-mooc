def filter_solutions():
    with open("solutions.csv", "r") as main_file:
        with open("correct.csv", "w") as correct_file:
            with open("incorrect.csv", "w") as incorrect_file:

                for line in main_file:
                    parts = line.strip().split(";")

                    if "+" in parts[1]:
                        numbers = parts[1].split("+")
                        value = int(numbers[0]) + int(numbers[1])

                    elif "-" in parts[1]:
                        numbers = parts[1].split("-")
                        value = int(numbers[0]) - int(numbers[1])

                    if value == int(parts[2]):
                        correct_file.write(line)
                    else:
                        incorrect_file.write(line)

if __name__ == "__main__":
    filter_solutions()

# Write your solution here
