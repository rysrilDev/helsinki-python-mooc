
from difflib import get_close_matches

word_list = []

with open("wordlist.txt", "r") as file:
    for line in file:
        word_list.append(line.strip())

text = input("write text: ")
parts = text.split()

misspelled = []

for word in parts:
    if word.lower() in word_list:
        print(word, end=" ")
    else:
        print("*" + word + "*", end=" ")
        misspelled.append(word)

print()
print("suggestions:")

for word in misspelled:
    suggestions = get_close_matches(word.lower(), word_list)

    print(word + ": ", end="")

    for i in range(len(suggestions)):
        print(suggestions[i], end="")

        if i < len(suggestions) - 1:
            print(", ", end="")

    print()


# Write your solution here