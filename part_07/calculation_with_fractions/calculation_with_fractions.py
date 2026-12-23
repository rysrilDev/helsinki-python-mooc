from fractions import Fraction

def fractionate(amount: int):
    my_list = []
    i = 0

    while i < amount:
        my_list.append(Fraction(1, amount))
        i += 1

    return my_list




# Write your solution here

if __name__ == "__main__":
    for p in fractionate(3):
        print(p)