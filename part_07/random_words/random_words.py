from random import choice

def words(n: int, beginning: str):

    with open("words.txt", "r") as file:
        words = file.read().split()
        word_list = []
        matching_words = []

        for i in words:
            if i.startswith(beginning):
                matching_words.append(i)

        if len(matching_words) < n:
            raise ValueError


        while len(word_list) < n:
            word = choice(words)

            if word.startswith(beginning) and (word not in word_list):
                word_list.append(word)
        return word_list



# Write your solution here

if __name__ == "__main__":
    word_list = words(3, "ca")
    for word in word_list:
        print(word)