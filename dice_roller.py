import random as rd
import msvcrt

print("Dice Roller 🎲")

roll_history=[]

roll_counts = {i: 0 for i in range(1, 7)}

dice_faces = {
    1: (
        "┌───────┐",
        "│       │",
        "│   ●   │",
        "│       │",
        "└───────┘" 
    ),
    2: (
        "┌───────┐",
        "│ ●     │",
        "│       │",
        "│     ● │",
        "└───────┘"
    ),
    3: (
        "┌───────┐",
        "│ ●     │",
        "│   ●   │",
        "│     ● │",
        "└───────┘"
    ),
    4: (
        "┌───────┐",
        "│ ●   ● │",
        "│       │",
        "│ ●   ● │",
        "└───────┘"
    ),
    5: (
        "┌───────┐",
        "│ ●   ● │",
        "│   ●   │",
        "│ ●   ● │",
        "└───────┘"
    ),
    6: (
        "┌───────┐",
        "│ ●   ● │",
        "│ ●   ● │",
        "│ ●   ● │",
        "└───────┘"
    )
}

print("\nPress any key to roll. Press q to quit.\n")

while True:
    key=msvcrt.getch()
    char = key.decode('utf-8').lower()
    if char == 'q':
        print("\nThanks for playing!\n")
        print("To view your roll history, press h.\n")
        print("To view the number frequency from your rolls, press f.\n")
        print("To view both, press b.\n")
        k1=msvcrt.getch()
        c1=k1.decode('utf-8').lower()
        if c1 == 'h':
            print("\n🎲 Roll history:\n")
            print(f"{'Roll no.':<10}{'Value':<10}")
            print("-" * 20)
            for i, roll in enumerate(roll_history, 1):
                print(f"{i:<10}{roll:<10}")
            break

        elif c1 == 'f':
            print("\n📊 Roll Frequency")
            print(f"{'Face':<6}{'Count':<8}{'Bar'}")
            print("-" * 30)
            for face in range(1, 7):
                count = roll_counts[face]
                bar = '🎲' * min(count, 50)
                print(f"{face:<6}{count:<8}{bar}")
            break


        elif c1 == 'b':
            print("\n🎲 Roll History")
            print(f"{'Roll no.':<10}{'Value':<10}")
            print("-" * 20)
            for i, roll in enumerate(roll_history, 1):
                print(f"{i:<10}{roll:<10}")

            print("\n📊 Roll Frequency")
            print(f"{'Face':<6}{'Count':<8}{'Bar'}")
            print("-" * 30)
            for face in range(1, 7):
                count = roll_counts[face]
                bar = '🎲' * min(count, 50)
                print(f"{face:<6}{count:<8}{bar}")
            break


        else:
            break

    roll=rd.randint(1,6)
    roll_history.append(roll)
    roll_counts[roll] += 1
    print(f"\nYou rolled: {roll}\n")
    for line in dice_faces[roll]:
        print(line)