"""
Gun System
Handles:
- Shooting
- Reloading
- Heat
- Weapon jams
- Weapon switching
"""

import random
import time

from config import (
    WEAPONS,
    MAX_HEAT,
    HEAT_PER_SHOT,
    HEAT_COOLDOWN,
)

from assets.messages import fire


class Gun:

    def __init__(self, weapon_name):

        if weapon_name not in WEAPONS:
            raise ValueError(f"{weapon_name} does not exist.")

        self.name = weapon_name

        self.magazine_size = WEAPONS[self.name]["magazine"]
        self.damage = WEAPONS[self.name]["damage"]
        self.reload_speed = WEAPONS[self.name]["reload"]
        self.fire_rate = WEAPONS[self.name]["fire_rate"]

        self.ammo = self.magazine_size

        self.heat = 0

        self.jammed = False

        self.total_shots = 0

        self.reloads = 0

    # -------------------------
    # FIRE
    # -------------------------

    def shoot(self):

        if self.jammed:
            print("Weapon is jammed.")
            return None

        if self.heat >= MAX_HEAT:
            print("Weapon overheated.")
            return None

        if self.ammo <= 0:
            print("Magazine Empty.")
            return None

        self.ammo -= 1

        self.total_shots += 1

        self.heat += HEAT_PER_SHOT

        print(fire())

        damage = random.randint(
            self.damage[0],
            self.damage[1]
        )

        self.random_jam()

        time.sleep(self.fire_rate)

        return damage

    # -------------------------
    # RELOAD
    # -------------------------

    def reload(self):

        if self.ammo == self.magazine_size:
            print("Magazine already full.")
            return

        print("\nReloading", end="", flush=True)

        for _ in range(6):
            print(".", end="", flush=True)
            time.sleep(self.reload_speed / 6)

        print()

        self.ammo = self.magazine_size

        self.reloads += 1

        self.jammed = False

        print("Magazine inserted.")

    # -------------------------
    # HEAT
    # -------------------------

    def cool_down(self):

        if self.heat > 0:

            self.heat -= HEAT_COOLDOWN

            if self.heat < 0:
                self.heat = 0

    # -------------------------
    # RANDOM JAM
    # -------------------------

    def random_jam(self):

        chance = random.randint(1, 100)

        if chance <= 3:
            self.jammed = True

    # -------------------------
    # CLEAR JAM
    # -------------------------

    def clear_jam(self):

        if not self.jammed:
            return

        print("Clearing weapon...")

        time.sleep(1.5)

        self.jammed = False

        print("Weapon Ready.")

    # -------------------------
    # CHANGE GUN
    # -------------------------

    def change_weapon(self, weapon_name):

        if weapon_name not in WEAPONS:
            return

        self.name = weapon_name

        self.magazine_size = WEAPONS[self.name]["magazine"]

        self.damage = WEAPONS[self.name]["damage"]

        self.reload_speed = WEAPONS[self.name]["reload"]

        self.fire_rate = WEAPONS[self.name]["fire_rate"]

        self.ammo = self.magazine_size

        self.heat = 0

        self.jammed = False

    # -------------------------
    # STATUS
    # -------------------------

    def ammo_bar(self):

        filled = "█" * self.ammo

        empty = "□" * (self.magazine_size - self.ammo)

        return filled + empty

    def heat_bar(self):

        bars = 10

        filled = int((self.heat / MAX_HEAT) * bars)

        empty = bars - filled

        return "█" * filled + "□" * empty

    # -------------------------
    # INFO
    # -------------------------

    def info(self):

        return {
            "Weapon": self.name,
            "Ammo": self.ammo,
            "Magazine": self.magazine_size,
            "Heat": self.heat,
            "Reloads": self.reloads,
            "Shots": self.total_shots,
            "Jammed": self.jammed
        }