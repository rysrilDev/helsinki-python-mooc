from string import ascii_lowercase, digits
from random import choice

def generate_strong_password(length: int, add_numbers: bool, add_special: bool):
    special_chars = "!?=+-()#"
    all_chars = f"{ascii_lowercase}"

    if add_numbers == True:
        all_chars += f"{digits}"
    if add_special == True:
        all_chars += f"{special_chars}"

    while True:
        pswrd = ""

        for _ in range(length):
            letter = choice(all_chars)
            pswrd += letter

        has_number = any(number in pswrd for number in digits)
        has_special = any(spec_char in pswrd for spec_char in special_chars)
        has_lowercase = any(char in pswrd for char in ascii_lowercase)

        if (not add_numbers or has_number) and (not add_special or has_special) and (has_lowercase):
            break

    return pswrd


# Write your solution here

if __name__ == "__main__":
    for i in range(10):
        print(generate_strong_password(6, False, True))