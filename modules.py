from abc import ABC, abstractmethod
import math

class Unit(ABC):
    def __init__(self, strength, dexterity, constitution, wisdom, intelligence, charisma):
        self.strength = strength
        self.dexterity = dexterity
        self.constitution = constitution
        self.wisdom = wisdom
        self.intelligence = intelligence
        self.charisma = charisma

    @abstractmethod
    def calculate_max_health(self):
        pass

    @abstractmethod
    def calculate_damage(self):
        pass

    @abstractmethod
    def calculate_defense(self):
        pass


class Character(Unit):
    def __init__(self, character_class, strength, dexterity, constitution, wisdom, intellegence, charisma):
        self.strength = strength
        self.dexterity = dexterity
        self.constitution = constitution
        self.wisdom = wisdom
        self.intellegence = intellegence
        self.charisma = charisma
        self.character_class = character_class
        self.max_health = self.calculate_max_health()
        self.damage = self.calculate_damage()
        self.defense = self.calculate_defense()
    
    def calculate_max_health(self):
        return math.floor((self.constitution * 10) + (self.strength // 2))
    
    def calculate_damage(self):
        if self.character_class == 'warrior':
            return math.floor((self.strength * 2.2) + (self.constitution // 3))
        elif self.character_class == 'mage':
            return math.floor((self.intellegence * 2.5) + (self.wisdom // 2))
        elif self.character_class == 'hunter':
            return math.floor((self.dexterity * 1.9) + (self.strength // 3))
        else:
            return 0
    
    def calculate_defense(self):
        if self.character_class == 'warrior':
            return math.floor((self.constitution * 1.8) + (self.strength // 4))
        elif self.character_class == 'mage':
            return math.floor((self.wisdom * 1.3) + (self.intellegence // 6))
        elif self.character_class == 'hunter':
            return math.floor((self.dexterity * 1.6) + (self.constitution // 5))
        else:
            return 0
    

class Monster(Unit):
    def __init__(self, strength, dexterity, constitution, wisdom, intellegence, charisma):
        self.strength = strength
        self.dexterity = dexterity
        self.constitution = constitution
        self.wisdom = wisdom
        self.intellegence = intellegence
        self.charisma = charisma
        self.max_health = self.calculate_max_health()
        self.damage = self.calculate_damage()
        self.defense = self.calculate_defense()
    
    def calculate_max_health(self):
        return math.floor((self.constitution * 8) + (self.strength // 3))
    
    def calculate_damage(self):
        return math.floor((self.strength * 2) + (self.constitution // 5))
    
    def calculate_defense(self):
        return math.floor((self.constitution * 1,2) + (self.strength // 5))