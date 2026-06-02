class Enemy():
    def __init__(self, hp, dmg):
        self.hp = hp
        self.dmg = dmg

    def info(self):
        print("┌─── ENEMY STATS ──────────")
        print(f"│  ❤️  HP     : {self.hp}")
        print(f"│  ⚔️  Damage : {self.dmg}")
        print("└──────────────────────────")

    def attack_1(self):
        print(f"  🔄 Enemy healed! HP is now {self.hp + self.dmg}")
        self.hp = self.hp + self.dmg

    def attack_2(self, hero):
        print(f"  🗡️  Enemy attacked you! Dealt {self.dmg} damage.")
        hero.hp = hero.hp - self.dmg

class Bandit(Enemy):
    def sp_attack(self, hero):
        print("  💢 Bandit used Special Attack!")
        hero.hp = hero.hp - self.dmg * 2

class Bandit_Boss(Enemy):
    def sp_attack(self, hero):
        print("  👹 Bandit Boss used Special Attack!")
        hero.hp = hero.hp - self.dmg
        self.hp = self.hp + self.dmg