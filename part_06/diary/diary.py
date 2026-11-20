

while True:
    with open("diary.txt", "r") as file:
        file.read()

    print("1 - add an entry, 2 - read entries, 0 - quit")
    answer = int(input("Function: "))

    if answer == 0:
        break
    elif answer == 1:
        entry = input("Diary entry: ")
        with open("diary.txt", "a") as file:
            file.write(f"{entry}\n")
            print("Diary saved")
    elif answer == 2:
        print("Entries: ")
        with open("diary.txt", "r") as file:
                for line in file:
                    print(line)
print("Bye now!")

# Write your solution here