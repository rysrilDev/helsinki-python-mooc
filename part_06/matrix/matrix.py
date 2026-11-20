def matrix_sum():
    value = 0

    with open("matrix.txt") as file:
        for line in file:
            line = line.strip()
            numbers = line.split(",")

            for number in numbers:
                value += int(number)
    return value


def matrix_max():
    all_numbers = []

    with open("matrix.txt") as file:
        all_numbers = []

        for line in file:
            for n in line.strip().split(","):
                all_numbers.append(int(n))
    return max(all_numbers)



def row_sums():
    all_sums = []


    with open("matrix.txt") as file:
        for line in file:
            line = line.strip()
            numbers = line.split(",")
            add = 0

            for number in numbers:
                add += int(number)
            all_sums.append(add)
    return all_sums

# write your solution here

if __name__ == "__main__":
    sum_of_the_matrix = matrix_sum()
    greatest = matrix_max()
    all_sums = row_sums()

    print(sum_of_the_matrix)
    print(greatest)
    print(all_sums)