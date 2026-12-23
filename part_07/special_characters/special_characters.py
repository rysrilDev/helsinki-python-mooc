from string import ascii_letters, punctuation

def separate_characters(my_string: str):
        parts_tuple = ()
        letters = ""
        punctuations = ""
        other = ""
        i = 0

        while i < len(my_string):
            letter = my_string[i]
            i += 1

            if letter in ascii_letters:
                letters += letter
            elif letter in punctuation:
                punctuations += letter
            else:
                other += letter

        parts_tuple = letters, punctuations, other
        return parts_tuple

# Write your solution here

if __name__ == "__main__":
    parts = separate_characters("Olé!!! Hey, are ümläüts wörking?")
    print(parts[0])
    print(parts[1])
    print(parts[2])