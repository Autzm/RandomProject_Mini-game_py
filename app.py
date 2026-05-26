import random
#----------------------------------------------------
def main():
    character_hp = 25000
    bandit_hp = 25000

    print("========================================")
    print("         DND BATTLE GAME")
    print("========================================")
    print("  Objective: Defeat the Bandit!")
    print("========================================")

    while True:
        main_interface()
        user_choice = int(input("Enter your choice: "))
        damage = main_moveset(user_choice)
        print("========================================")
        print(f"Your dmg: {damage}")

        if user_choice == 2:
            self_damage = int(damage / 2)
            print(f"Self damage: {self_damage}")
            character_hp -= self_damage

        if bandit_hp > 0:
            bandit_hp -= damage

        if bandit_hp <= 0:
            stats(character_hp, bandit_hp)
            print("You Won!")
            print("========================================")
            break

        bandit_dmg = bandit_damage()
        print("========================================")
        print(f"Bandit dmg: {bandit_dmg}")
        character_hp -= bandit_dmg

        if character_hp <= 0:
            stats(0, bandit_hp)
            print("Game over. You lost!")
            print("========================================")
            break

        stats(character_hp, bandit_hp)
#----------------------------------------------------
def main_moveset(user_choice):
    if user_choice == 1:
        damage = 150 * random.randint(1, 6)
    elif user_choice == 2:
        damage = 1000 * random.randint(1, 6)
    return damage
#----------------------------------------------------
def main_interface():
    print("========================================")
    print("1. Attack       (150 x Dice Roll)")
    print("2. Risk Attack  (1000 x Dice Roll, half damages you)")
    print("========================================")
#----------------------------------------------------
def stats(character_hp, bandit_hp):
    print("========================================")
    print(f"Your HP:    {character_hp}")
    print(f"Bandit HP:  {bandit_hp}")
    print("========================================")
#----------------------------------------------------
def bandit_damage():
    damage = 300 * random.randint(1, 10)
    return damage
#----------------------------------------------------
if __name__ == "__main__":
    main()