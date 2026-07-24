"""
Enemy System

Handles:
- Enemy spawning
- Boss spawning
- Health
- Damage
- Rewards
- Dodge chance
"""

import random

from assets.ascii_art import ENEMY, BOSS


ENEMY_TYPES = {

    "Grunt": {
        "health": (60, 90),
        "damage": (5, 12),
        "xp": 50,
        "credits": 20,
        "dodge": 5,
        "boss": False
    },

    "Heavy": {
        "health": (100, 140),
        "damage": (10, 18),
        "xp": 80,
        "credits": 35,
        "dodge": 3,
        "boss": False
    },

    "Elite": {
        "health": (140, 200),
        "damage": (15, 24),
        "xp": 120,
        "credits": 50,
        "dodge": 10,
        "boss": False
    },

    "Boss": {
        "health": (300, 450),
        "damage": (20, 35),
        "xp": 300,
        "credits": 150,
        "dodge": 8,
        "boss": True
    }

}


NAMES = [

    "Ghost",

    "Viper",

    "Crusher",

    "Titan",

    "Reaper",

    "Fury",

    "Hunter",

    "Shadow",

    "Phantom",

    "Executioner"

]


class Enemy:

    def __init__(self, enemy_type="Grunt"):

        data = ENEMY_TYPES[enemy_type]

        self.enemy_type = enemy_type

        self.name = random.choice(NAMES)

        self.max_health = random.randint(

            data["health"][0],

            data["health"][1]

        )

        self.health = self.max_health

        self.damage = data["damage"]

        self.reward_xp = data["xp"]

        self.reward_credits = data["credits"]

        self.dodge = data["dodge"]

        self.is_boss = data["boss"]

    # ----------------------------------
    # HEALTH
    # ----------------------------------

    def take_damage(self, damage):

        self.health -= damage

        if self.health < 0:

            self.health = 0

    def alive(self):

        return self.health > 0

    # ----------------------------------
    # ATTACK
    # ----------------------------------

    def attack(self):

        return random.randint(

            self.damage[0],

            self.damage[1]

        )

    # ----------------------------------
    # DODGE
    # ----------------------------------

    def dodge_attack(self):

        chance = random.randint(1, 100)

        return chance <= self.dodge

    # ----------------------------------
    # HEALTH BAR
    # ----------------------------------

    def health_bar(self):

        bars = 20

        filled = int(

            (self.health / self.max_health) * bars

        )

        empty = bars - filled

        return "█" * filled + "□" * empty

    # ----------------------------------
    # ASCII
    # ----------------------------------

    def artwork(self):

        if self.is_boss:

            return BOSS

        return ENEMY

    # ----------------------------------
    # INFO
    # ----------------------------------

    def info(self):

        return {

            "Name": self.name,

            "Type": self.enemy_type,

            "Health": self.health,

            "Max Health": self.max_health,

            "Damage": self.damage,

            "XP": self.reward_xp,

            "Credits": self.reward_credits,

            "Boss": self.is_boss

        }


# ======================================
# ENEMY FACTORY
# ======================================

def spawn_enemy(kills):

    """
    Boss every 10 kills.
    """

    if kills > 0 and kills % 10 == 0:

        return Enemy("Boss")

    roll = random.randint(1, 100)

    if roll <= 60:

        return Enemy("Grunt")

    elif roll <= 90:

        return Enemy("Heavy")

    return Enemy("Elite")