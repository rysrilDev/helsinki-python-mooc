import json

def print_persons(filename: str):
    with open(filename) as file:
        data = file.read()
    people = json.loads(data)

    for person in people:
        hobbies = ""
        for hobby in person["hobbies"]:
            hobbies += f"{hobby}, "
        hobbies = hobbies[:-2]
        print(f"{person["name"]} {person["age"]} years ({hobbies})")

# Write your solution here

if __name__ == "__main__":
    print_persons("file1.json")