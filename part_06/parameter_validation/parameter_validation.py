def new_person(name: str, age: int):

    if (len(name.split()) < 2) or (len(name) > 40) or (name == "") or (age < 0) or (age > 150):
        raise ValueError
    else:
        my_tuple = (name, age)
    return my_tuple

if __name__ == "__main__":
    try:
        my_tuple = new_person('Andrew', 32)
    except:
        print("Error")

# Write your solution here