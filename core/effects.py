"""
Visual Effects

Everything related to animations and visual feedback.
"""

import random
import time

from utils.clear import clear


# ======================================
# TYPEWRITER
# ======================================

def typewriter(text, speed=0.03):

    for char in text:

        print(char, end="", flush=True)

        time.sleep(speed)

    print()


# ======================================
# LOADING DOTS
# ======================================

def loading(text="Loading", dots=5, speed=0.3):

    print(text, end="", flush=True)

    for _ in range(dots):

        print(".", end="", flush=True)

        time.sleep(speed)

    print()


# ======================================
# COUNTDOWN
# ======================================

def countdown(seconds):

    for number in range(seconds, 0, -1):

        print(number)

        time.sleep(1)

    print("GO!\n")


# ======================================
# RELOAD ANIMATION
# ======================================

def reload_animation(seconds):

    print()

    print("Reloading", end="", flush=True)

    pieces = 8

    pause = seconds / pieces

    for _ in range(pieces):

        print(".", end="", flush=True)

        time.sleep(pause)

    print()

    print("Magazine Inserted!")

    time.sleep(.5)


# ======================================
# RECOIL
# ======================================

def recoil(text="💥 BANG!"):

    spaces = random.randint(0, 6)

    print((" " * spaces) + text)


# ======================================
# SCREEN SHAKE
# ======================================

def screen_shake(times=8):

    for _ in range(times):

        clear()

        print("\n" * random.randint(0, 2))

        print((" " * random.randint(0, 5)) + "💥")

        time.sleep(.03)

    clear()


# ======================================
# JAM
# ======================================

def weapon_jammed():

    print()

    print("=" * 40)

    print("⚠️  WEAPON JAMMED")

    print("=" * 40)

    time.sleep(1)


# ======================================
# OVERHEAT
# ======================================

def overheat():

    print()

    print("🔥" * 8)

    print("WEAPON OVERHEATED")

    print("Cooling Down...")

    print("🔥" * 8)

    time.sleep(2)


# ======================================
# HEADSHOT
# ======================================

def headshot():

    print()

    print("☠" * 18)

    print("      HEADSHOT!")

    print("☠" * 18)

    time.sleep(.7)


# ======================================
# CRITICAL HIT
# ======================================

def critical():

    print()

    print("★" * 25)

    print("CRITICAL HIT!")

    print("★" * 25)

    time.sleep(.6)


# ======================================
# COMBO
# ======================================

def combo(combo):

    if combo < 2:

        return

    print()

    print(f"🔥 COMBO x{combo}")

    if combo == 5:

        print("DOUBLE KILL")

    elif combo == 10:

        print("TRIPLE KILL")

    elif combo == 15:

        print("DOMINATING")

    elif combo == 20:

        print("UNSTOPPABLE")

    elif combo >= 30:

        print("LEGENDARY")

    print()


# ======================================
# LEVEL UP
# ======================================

def level_up(level):

    print()

    print("=" * 40)

    print("LEVEL UP!")

    print(f"LEVEL {level}")

    print("=" * 40)

    time.sleep(1)


# ======================================
# ACHIEVEMENT
# ======================================

def achievement(name):

    print()

    print("🏆" * 12)

    print(f"Achievement Unlocked")

    print(name)

    print("🏆" * 12)

    time.sleep(1)


# ======================================
# BOSS WARNING
# ======================================

def boss_warning():

    clear()

    print()

    print("!" * 45)

    print()

    print("          BOSS INCOMING")

    print()

    print("!" * 45)

    time.sleep(2)

    clear()


# ======================================
# HEALTH BAR
# ======================================

def progress_bar(current, maximum, length=20):

    filled = int((current / maximum) * length)

    empty = length - filled

    return "█" * filled + "□" * empty


# ======================================
# GAME OVER
# ======================================

def game_over():

    clear()

    print()

    print("#" * 45)

    print()

    print("        GAME OVER")

    print()

    print("#" * 45)

    time.sleep(2)


# ======================================
# MISSION COMPLETE
# ======================================

def mission_complete():

    clear()

    print()

    print("=" * 45)

    print()

    print("     MISSION COMPLETE")

    print()

    print("=" * 45)

    time.sleep(2)


# ======================================
# PAUSE
# ======================================

def pause():

    input("\nPress Enter to continue...")