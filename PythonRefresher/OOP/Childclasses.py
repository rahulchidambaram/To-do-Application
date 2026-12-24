from Enemy import *
import random

# Child class
class Zombie(Enemy):
    def __init__(self, health, attack_damage):
        super().__init__(type_of_enemy='Zombie', health=health, attack_damage=attack_damage)

    # Method overriding
    def talk(self):
        print("** Grumbling")

    def spread_disease(self):
        print("The zombie spreads disease to nearby humans.")

    def special_attack(self):
        did_special_attack_work = random.random() < 0.5  # 50% chance of special attack working
        if did_special_attack_work:
            self.health += 2  # Increase health by 2
            print("Zombie regenerates health by 2 HP!")


class Ogre(Enemy):
    def __init__(self, health, attack_damage):
        super().__init__(type_of_enemy='Ogre', health=health, attack_damage=attack_damage)

    # Method overriding
    def talk(self):
        print("** Roaring")

    def smash(self):
        print("The ogre smashes everything in its path.")

    def special_attack(self):
        did_special_attack_work = random.random() < 0.2  # 20% chance of special attack working
        if did_special_attack_work:
            self.attack_damage += 4  # Increase attack damage by 4
            print("Ogre gains increased attack power by 4!")