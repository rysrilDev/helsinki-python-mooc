def read_input(sentence: str, n1: int, n2: int):
    while True:
        try:
            number = int(input(sentence))
            if number >= n1 and number <= n2:
                print(f"You typed in: {number}")
                return number
        except ValueError:
            pass
        print(f"You must type in an integer between {n1} and {n2}")
# Write your solution here

if __name__ == "__main__":
    number = read_input("Please type in a number: ", 5, 10)
