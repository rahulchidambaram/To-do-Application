from Enemy import *
from Childclasses import *
from Hero import *
from Weapon import *

zombie = Zombie(10, 1)
ogre = Ogre(20, 3)
big_zombie = Zombie(10, 50)

hero = Hero(10, 1)
weapon = Weapon("Sword", 5)
hero.weapon = weapon  # Assign the weapon to the hero
hero.equip_weapon()  # Equip the weapon to the hero


# Polymorphism: The ability of different classes to be treated as instances of the same class through inheritance.
# def battle(e: Enemy):
#     e.talk()
#     e.attack()

# battle(zombie)
# battle(ogre)

def battle(e1: Enemy, e2: Enemy):
    e1.talk()
    e2.talk()

    while e1.health > 0 and e2.health > 0:
        print("---------Battle Ground-------------")

        e1.special_attack()
        e2.special_attack()
        print(f"{e1.get_type_of_enemy()}: {e1.health} HP left")
        print(f"{e2.get_type_of_enemy()}: {e2.health} HP left")
        e2.attack()
        e1.health -= e2.attack_damage
        e1.attack()
        e2.health -= e1.attack_damage

    print("----------------------")    

    if e1.health > 0:
        print(f"{e1.get_type_of_enemy()} wins the battle!")
    else:
        print(f"{e2.get_type_of_enemy()} wins the battle!")

# battle(zombie, ogre)

# composition
def hero_battle(hero: Enemy, enemy: Enemy):
    enemy.talk()

    while hero.health > 0 and enemy.health > 0:
        print("---------Battle Ground-------------")
        enemy.special_attack()

        print(f"Hero: {hero.health} HP left")
        print(f"Enemy: {enemy.health} HP left")
        enemy.attack()
        hero.health -= enemy.attack_damage
        hero.attack()
        enemy.health -= hero.attack_damage

    print("----------------------")    

    if hero.health > 0:
        print("Hero wins the battle!")
    else:
        print("Enemy wins the battle!")

hero_battle(hero, zombie)


# zombie.__type_of_enemy = 'Vampire'
# print("----------------------")
# print(zombie.talk(), zombie.walk_forward(), zombie.spread_disease())
# print("----------------------")
# print(ogre.talk(), ogre.walk_forward(), ogre.smash())
# print("----------------------")

# print(f"{zombie.get_type_of_enemy()} has {zombie.health} health and can deal {zombie.attack_damage} damage.")
# print(f"{big_zombie.get_type_of_enemy()} has {big_zombie.health} health and can deal {big_zombie.attack_damage} damage.")