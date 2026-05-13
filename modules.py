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
        self.spells = []
        self.mana = 0

    @abstractmethod
    def calculate_max_health(self):
        pass

    @abstractmethod
    def calculate_damage(self):
        pass

    @abstractmethod
    def calculate_defense(self):
        pass

    def add_spell(self, spell):
        self.spells.append(spell)
    
    def cast_spell(self, index):
        if index < 0 or index >= len(self.spells):
            raise IndexError
        spell = self.spells[index]
        if spell.mana_cost < self.mana:
            self.mana -= spell.mana_cost
            return spell.cast()
        else:
            return 0


class Character(Unit):
    def __init__(self, character_class, strength, dexterity, constitution, wisdom, intellegence, charisma):
        self.strength = strength
        self.dexterity = dexterity
        self.constitution = constitution
        self.wisdom = wisdom
        self.intellegence = intellegence
        self.charisma = charisma
        self.character_class = character_class
        self.spells = []
        self.mana = 0
        self.max_health = self.calculate_max_health()
        self.damage = self.calculate_damage()
        self.defense = self.calculate_defense()
        self.max_mana = self.calculate_max_mana()
        self.mana = self.max_mana
    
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
    
    def calculate_max_mana(self):
        if self.character_class == 'warrior':
            return math.floor(self.intellegence + (self.strength // 2))
        elif self.character_class == 'mage':
            return math.floor((self.intellegence * 3) + self.wisdom)
        elif self.character_class == 'hunter':
            return math.floor((self.dexterity * 1.5) + (self.wisdom // 2))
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


class Spell(ABC):
    def __init__(self, name, damage, mana_cost):
        self.name = name
        self.damage = damage
        self.mana_cost = mana_cost

    @abstractmethod
    def cast(self):
        pass


class Fireball(Spell):
    def __init__(self):
        self.name = 'Fireball'
        self.damage = 30
        self.mana_cost = 10
    
    def cast(self):
        return self.damage


class IceLance(Spell):
    def __init__(self):
        self.name = 'IceLance'
        self.damage = 60
        self.mana_cost = 20
    
    def cast(self):
        return self.damage


class LightningBolt(Spell):
    def __init__(self):
        self.name = 'LightningBolt'
        self.damage = 100
        self.mana_cost = 35

    def cast(self):
        return self.damage
    