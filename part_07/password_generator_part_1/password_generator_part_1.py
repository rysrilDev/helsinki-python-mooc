from random import choice
from string import ascii_lowercase

def generate_password(lenght: int):
    password = ""

    for _ in range(lenght):
        if len(password) == lenght:
            continue

        password += choice(ascii_lowercase)

    return password

# Write your solution here

if __name__ == "__main__":
    for i in range(10):
        print(generate_password(8))