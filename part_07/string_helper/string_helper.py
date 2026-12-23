from string import ascii_letters, digits

def change_case(orig_string: str):
    sentence = ""
    for character in orig_string:
        if character.isupper():
            character = character.lower()
        elif character.islower():
            character = character.upper()
        sentence += character
    return sentence
            
def split_in_half(orig_string: str):
    fir_half = ""
    sec_half = ""

    length = len(orig_string)
    i = length // 2
    fir_half = orig_string[:i]
    sec_half = orig_string[i:length]
    return fir_half, sec_half

def remove_special_characters(orig_string: str):
    allowed = ascii_letters + digits + " "
    sentence = ""

    for character in orig_string:
        if character in allowed:
            sentence += character
    return sentence

# Write your solution here

if __name__ == "__main__":
    my_string = "Well hello there!"

    print(change_case(my_string))

    p1, p2 = split_in_half(my_string)

    print(p1)
    print(p2)

    m2 = remove_special_characters("This is a test, lets see how it gvoes!!!11!")
    print(m2)