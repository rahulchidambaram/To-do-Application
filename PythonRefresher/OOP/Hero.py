from Weapon import *

class Hero():
    def __init__(self, health, attack_damage):
        self.health = health
        self.attack_damage = attack_damage
        self.is_weapon_equipped = False  # Initialize weapon equipped status as False
        self.weapon: Weapon = None  # Initialize weapon as None

    def equip_weapon(self):
        if self.weapon is not None and not self.is_weapon_equipped:
            self.attack_damage += self.weapon.attack_increase  # Remove previous weapon's attack increase
            self.is_weapon_equipped = True

    def attack(self):
        print(f"The hero attacks with {self.attack_damage} damage.")