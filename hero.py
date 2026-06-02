class Hero():
    def __init__(self, hp, dmg):
        self.hp = hp
        self.dmg = dmg

    def attack_1(self):
        print(f"  💊 You healed! HP is now {self.hp + self.dmg}")
        self.hp += self.dmg

    def attack_2(self, enemy):
        print(f"  ⚔️  You attacked! Dealt {self.dmg} damage.")
        enemy.hp = enemy.hp - self.dmg

    def info(self):
        print("\n┌─── YOUR STATS ───────────")
        print(f"│  ❤️  HP     : {self.hp}")
        print(f"│  ⚔️  Damage : {self.dmg}")
        print("└──────────────────────────")

class Assasin(Hero):
    def choose(self):
        print("  ✅ Character Selected: Assassin")

    def sp_attack(self, enemy):
        print(f"  💥 Assassin Special! Dealt {self.dmg * 2} damage!")
        enemy.hp = enemy.hp - self.dmg * 2

class Fighter(Hero):
    def choose(self):
        print("  ✅ Character Selected: Fighter")

    def sp_attack(self, enemy):
        print(f"  💥 Fighter Special! Dealt {self.dmg} damage and healed {self.dmg} HP!")
        enemy.hp = enemy.hp - self.dmg
        self.hp = self.hp + self.dmg