# Parent class
class Enemy:
    type_of_enemy: str
    health: int
    attack_damage: int

    def __init__(self, type_of_enemy, health=10, attack_damage=1):
        #initialize the attributes of the class
        ## __ -> Encapsulation
        self.__type_of_enemy = type_of_enemy
        self.health = health
        self.attack_damage = attack_damage

    def talk(self):
        print(f"I am a {self.__type_of_enemy}. Be prepared to fight!")

    def walk_forward(self):
        print(f"The {self.__type_of_enemy} is walking forward.")

    def attack(self):
        print(f"The {self.__type_of_enemy} attacks with {self.attack_damage} damage.")    

    # Getter method for type_of_enemy
    def get_type_of_enemy(self):
        return self.__type_of_enemy

    def special_attack(self):
        print(f"The {self.__type_of_enemy} doesn't have a special attack!")