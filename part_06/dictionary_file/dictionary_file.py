with open("dictionary.txt", "a") as file:
    pass

dictionary = {}

with open("dictionary.txt", "r") as file:
    for line in file:
        line = line.strip()

        if line:
            parts = line.split(";")
            dictionary[parts[0]] = parts[1]

while True:
    print("1 - Add word, 2 - Search, 3 - Quit")
    function = input("Function: ")

    if function == "1":
        finnish = input("The word in Finnish: ")
        english = input("The word in English: ")

        dictionary[finnish] = english

        with open("dictionary.txt", "a") as file:
            file.write(f"{finnish};{english}\n")

        print("Dictionary entry added")

    elif function == "2":
        search = input("Search term: ").lower()

        for finnish, english in dictionary.items():
            if search in finnish.lower() or search in english.lower():
                print(f"{finnish} - {english}")

    elif function == "3":
        print("Bye!")
        break


# Write your solution here
