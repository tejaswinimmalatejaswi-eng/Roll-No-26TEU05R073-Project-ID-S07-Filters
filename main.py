from filters import *

def show(result):
    if not result:
        print("No players match your choice.")
        return
    for n, s, a in result:
        print(f"{n:<8}{s:<10}{a}")
    print("Total players:", len(result))

players = load_players("sports.txt")
while True:
    print("\n1.Sport  2.Age group  3.Both  4.Exit")
    ch = input("Choice: ")
    if ch == "4":
        break
    if ch not in ("1", "2", "3"):
        print("Invalid choice."); continue
    result = players
    if ch in ("1", "3"):
        result = by_sport(result, input("Sport: ").strip())
    if ch in ("2", "3"):
        g = input("Age group (1=10-14, 2=15-19, 3=20-30): ").strip()
        if g not in AGE_GROUPS:
            print("Invalid age group."); continue
        result = by_age(result, *AGE_GROUPS[g])
    show(result)
