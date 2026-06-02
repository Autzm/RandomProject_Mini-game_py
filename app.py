import random
from hero import Assasin
from hero import Fighter
from enemy import Bandit
from enemy import Bandit_Boss

def main():
    welcome_display()
    choice = character_selection()
    match choice:
        case 1:
            hero = Assasin(80, 20)
        case 2:
            hero = Fighter(120, 15)
        case 3:
            print("❌ Invalid Choice")

    enemies = [Bandit(50, 10), Bandit_Boss(150, 18)]
    for enemy in enemies:
        while True:
            hero.info()
            enemy.info()
            choice = move_selection()
            match choice:
                case 1:
                    hero.attack_1()
                case 2:
                    hero.attack_2(enemy)
                case 3:
                    hero.sp_attack(enemy)

            eChoice = random.randint(1, 3)
            match eChoice:
                case 1:
                    enemy.attack_1()
                case 2:
                    enemy.attack_2(hero)
                case 3:
                    enemy.sp_attack(hero)

            if enemy.hp <= 0:
                print("\n🏆 ═══════════════════════")
                print("   YOU WIN! Enemy defeated!")
                print("═══════════════════════════\n")
                break
            elif hero.hp <= 0:
                print("\n💀 ═══════════════════════")
                print("     GAME OVER! You died!")
                print("═══════════════════════════\n")
                break

def welcome_display():
    print("\n╔══════════════════════════╗")
    print("║     FIGHT  SIMULATOR     ║")
    print("╚══════════════════════════╝\n")

def character_selection():
    print("Choose your Character:")
    print("  1. ⚔️  Assassin")
    print("  2. 🛡️  Fighter")
    print("─────────────────────────")
    choice = int(input("  Enter choice: "))
    return choice

def move_selection():
    print("\n─────────────────────────")
    print("Select your Move:")
    print("  1. 💊  Heal")
    print("  2. ⚔️  Damage")
    print("  3. 💥  Special Attack")
    print("─────────────────────────")
    mChoice = int(input("  Enter choice: "))
    return mChoice

if __name__ == "__main__":
    main()