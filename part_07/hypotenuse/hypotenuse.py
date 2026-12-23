from math import sqrt

def hypotenuse(leg1: float, leg2: float):
    return sqrt(leg1**2 + leg2**2)


# Write your solution here

if __name__ == "__main__":
    a = float(input("Number 1: "))
    b = float(input("Number2: "))

    print(hypotenuse(a, b))