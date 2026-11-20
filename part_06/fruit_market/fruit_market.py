def read_fruits():
    fruits = {}

    with open("fruits.csv") as file:
        for line in file:
            line = line.strip()
            parts = line.split(";")
            fruits[parts[0]] = float(parts[1])
    return fruits

# write your solution here

if __name__ == "__main__":
    dictionary = read_fruits()
    print(dictionary)