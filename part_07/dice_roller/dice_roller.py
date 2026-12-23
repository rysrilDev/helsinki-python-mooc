from random import choice

def roll(die: str):
    dieA = [3, 3, 3, 3, 3, 6]
    dieB = [2, 2, 2, 5, 5, 5]
    dieC = [1, 4, 4, 4, 4, 4]

    if die == "A":
        return choice(dieA)
    elif die == "B":
        return choice(dieB)
    elif die == "C":
        return choice(dieC)

    return

def play(die1: str, die2: str, times: int):
    won1 = 0
    won2 = 0
    tie = 0

    for i in range(times):

        die_01 = roll(die1)
        die_02 = roll(die2)

        if die_01 > die_02:
            won1 += 1
        elif die_01 == die_02:
            tie += 1
        else:
            won2 += 1
    return (won1, won2, tie)


# Write your solution here

if __name__ == "__main__":

    for i in range(20):
        print(roll("A"), " ", end="")
    print()
    for i in range(20):
        print(roll("B"), " ", end="")
    print()
    for i in range(20):
        print(roll("C"), " ", end="")
    print()

    result = play("A", "C", 1000)
    print(result)
    result = play("B", "B", 1000)
    print(result)