def find_words(search_term: str):
    all_words = []

    with open("words.txt", "r") as file:
        for word in file:
            word = word.strip()

            if search_term.startswith("*"):
                if word.endswith(search_term[1:]):
                    all_words.append(word)

            elif search_term.endswith("*"):
                if word.startswith(search_term[:-1]):
                    all_words.append(word)

            elif "." in search_term:
                if len(word) == len(search_term):
                    for i in range(len(search_term)):
                        if search_term[i] != "." and search_term[i] != word[i]:
                            break
                    else:
                        all_words.append(word)

            else:
                if word == search_term:
                    all_words.append(word)

    return all_words
# Write your solution here

if __name__ == "__main__":
    print(find_words("*vokes"))
    print(find_words("ca."))