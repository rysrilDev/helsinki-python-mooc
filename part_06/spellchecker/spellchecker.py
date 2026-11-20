text = input("Write text: ")

with open("wordlist.txt") as file:
    words = []
    for line in file:
        words.append(line.strip())

    result = []
    for word in text.split(" "):
        if word.lower() in words:
            print(word, end=" ")
        else:
            print(f"*{word}*", end=" ")
# write your solution here
