import random

GUN_SOUNDS = [
    "BANG!",
    "POW!",
    "BOOM!",
    "BLAM!",
    "PEW!",
    "KABOOM!"
]


def gunshot():
    print(random.choice(GUN_SOUNDS))


def reload():
    print("CLACK... CLICK...")


def jam():
    print("CLICK!")
    print("WEAPON JAMMED!")


def headshot():
    print("DING! HEADSHOT!")