import random

FIRE = [
    "BANG!",
    "BOOM!",
    "POW!",
    "BLAM!",
    "PEW!",
    "KABOOM!"
]

HEADSHOT = [
    "HEADSHOT!",
    "RIGHT BETWEEN THE EYES!",
    "TARGET DOWN!",
    "PERFECT SHOT!"
]

CRITICAL = [
    "CRITICAL HIT!",
    "MASSIVE DAMAGE!",
    "DEVASTATING SHOT!"
]

MISS = [
    "MISS!",
    "TARGET EVADED!",
    "SHOT WIDE!"
]

RANKS = [
    "Recruit",
    "Private",
    "Corporal",
    "Sergeant",
    "Lieutenant",
    "Captain",
    "Major",
    "Colonel",
    "Legend"
]


def fire():
    return random.choice(FIRE)


def headshot():
    return random.choice(HEADSHOT)


def critical():
    return random.choice(CRITICAL)


def miss():
    return random.choice(MISS)