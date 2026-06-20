import random

symbols = ["A", "A", "B", "B", "C", "C", "D", "D"]

random.shuffle(symbols)

revealed = [False] * len(symbols)
moves = 0

while not all(revealed):

    print("\nBoard:")

    for i in range(len(symbols)):
        if revealed[i]:
            print(symbols[i], end=" ")
        else:
            print(i + 1, end=" ")

    print()

    try:
        first = int(input("Choose first card: ")) - 1
        second = int(input("Choose second card: ")) - 1

        if first == second:
            print("Choose different cards.")
            continue

        print("Card 1:", symbols[first])
        print("Card 2:", symbols[second])

        moves += 1

        if symbols[first] == symbols[second]:
            revealed[first] = True
            revealed[second] = True
            print("Match Found!")
        else:
            print("Not a Match.")

    except:
        print("Invalid Input")

print("\nCongratulations!")
print(f"You completed the game in {moves} moves.")