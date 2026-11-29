name = input()
lvl = int(input())
hp = int(input())
print(f"Name: {name}, Level: {lvl}, HP: {hp}")
if lvl >= 10:
    print("Win")
else:
    print("Lose")