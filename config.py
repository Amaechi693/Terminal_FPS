"""
Global configuration for Terminal Assault
"""

# ===========================
# GAME SETTINGS
# ===========================

MAX_HEAT = 100
HEAT_PER_SHOT = 8
HEAT_COOLDOWN = 4

CRITICAL_CHANCE = 15
HEADSHOT_CHANCE = 7
MISS_CHANCE = 12

BOSS_EVERY = 10

PLAYER_HEALTH = 100

MAX_COMBO_TIME = 3

SAVE_FILE = "saves/stats.json"

# ===========================
# WEAPONS
# ===========================

WEAPONS = {

    "Glock": {
        "magazine": 17,
        "damage": (12, 20),
        "reload": 2.0,
        "fire_rate": 0.09,
    },

    "AK-47": {
        "magazine": 30,
        "damage": (15, 27),
        "reload": 2.6,
        "fire_rate": 0.07,
    },

    "M4A1": {
        "magazine": 30,
        "damage": (14, 25),
        "reload": 2.2,
        "fire_rate": 0.06,
    },

    "MP5": {
        "magazine": 32,
        "damage": (10, 18),
        "reload": 1.9,
        "fire_rate": 0.05,
    },

    "Desert Eagle": {
        "magazine": 7,
        "damage": (28, 40),
        "reload": 2.4,
        "fire_rate": 0.30,
    },

    "Sniper": {
        "magazine": 5,
        "damage": (60, 100),
        "reload": 3.4,
        "fire_rate": 1.1,
    }

}