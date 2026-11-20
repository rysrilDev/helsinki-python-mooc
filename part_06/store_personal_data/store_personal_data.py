def store_personal_data(person: tuple):
    line = f"{person[0]};{person[1]};{person[2]}"

    with open("people.csv", "a") as file:
        file.write(line)

if __name__ == "__main__":
    store_personal_data(("Paul Paulson", 37, 175.5))
# Write your solution here