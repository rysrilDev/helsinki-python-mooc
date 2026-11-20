def largest():    
    with open("numbers.txt") as numbers:
        numbers_list = []

        for line in numbers:
            numbers_list.append(int(line.strip()))

        return max(numbers_list)

# write your solution here

if __name__ == "__main__":
    biggest = largest()
    print(biggest)