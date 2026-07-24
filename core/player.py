"""
Player System

Handles:
- Health
- XP
- Levels
- Rank
- Weapons
- Statistics
- Combo
- Accuracy
"""

import time

from config import PLAYER_HEALTH
from assets.messages import RANKS
from core.gun import Gun


class Player:

    def __init__(self, name="Player"):

        self.name = name

        # Health
        self.max_health = PLAYER_HEALTH
        self.health = PLAYER_HEALTH

        # Progression
        self.level = 1
        self.xp = 0

        # Currency
        self.credits = 0

        # Statistics
        self.kills = 0
        self.deaths = 0

        self.shots_fired = 0
        self.shots_hit = 0

        self.headshots = 0
        self.critical_hits = 0

        self.damage_dealt = 0

        self.combo = 0
        self.best_combo = 0

        self.last_kill_time = 0

        # Inventory
        self.weapons = {
            "Glock": Gun("Glock")
        }

        self.current_weapon = self.weapons["Glock"]

        # Achievements
        self.achievements = []

    # ------------------------------------
    # HEALTH
    # ------------------------------------

    def take_damage(self, damage):

        self.health -= damage

        if self.health < 0:
            self.health = 0

    def heal(self, amount):

        self.health += amount

        if self.health > self.max_health:
            self.health = self.max_health

    def alive(self):

        return self.health > 0

    # ------------------------------------
    # WEAPONS
    # ------------------------------------

    def unlock_weapon(self, weapon_name):

        if weapon_name not in self.weapons:

            self.weapons[weapon_name] = Gun(weapon_name)

            print(f"\nUnlocked {weapon_name}!")

    def switch_weapon(self, weapon_name):

        if weapon_name not in self.weapons:

            print("Weapon Locked.")
            return

        self.current_weapon = self.weapons[weapon_name]

        print(f"Switched to {weapon_name}")

    # ------------------------------------
    # EXPERIENCE
    # ------------------------------------

    def gain_xp(self, amount):

        self.xp += amount

        while self.xp >= self.level * 100:

            self.xp -= self.level * 100

            self.level += 1

            print(f"\nLEVEL UP! -> Level {self.level}")

    # ------------------------------------
    # COMBAT
    # ------------------------------------

    def fired(self):

        self.shots_fired += 1

    def hit(self, damage):

        self.shots_hit += 1

        self.damage_dealt += damage

    def add_headshot(self):

        self.headshots += 1

    def add_critical(self):

        self.critical_hits += 1

    # ------------------------------------
    # KILLS
    # ------------------------------------

    def add_kill(self):

        self.kills += 1

        self.combo += 1

        self.last_kill_time = time.time()

        if self.combo > self.best_combo:

            self.best_combo = self.combo

        self.gain_xp(50)

        self.credits += 25

    def update_combo(self):

        if time.time() - self.last_kill_time > 3:

            self.combo = 0

    # ------------------------------------
    # RANK
    # ------------------------------------

    def rank(self):

        index = min(

            len(RANKS) - 1,

            self.level // 2

        )

        return RANKS[index]

    # ------------------------------------
    # ACCURACY
    # ------------------------------------

    def accuracy(self):

        if self.shots_fired == 0:

            return 0

        return round(

            (self.shots_hit / self.shots_fired) * 100,

            2

        )

    # ------------------------------------
    # ACHIEVEMENTS
    # ------------------------------------

    def check_achievements(self):

        earned = []

        if self.kills >= 10:

            earned.append("Hunter")

        if self.kills >= 50:

            earned.append("Elite Soldier")

        if self.kills >= 100:

            earned.append("Legend")

        if self.headshots >= 25:

            earned.append("Sharpshooter")

        if self.accuracy() >= 90 and self.shots_fired >= 50:

            earned.append("Dead Eye")

        for achievement in earned:

            if achievement not in self.achievements:

                self.achievements.append(achievement)

                print(f"\nAchievement Unlocked: {achievement}")

    # ------------------------------------
    # HEALTH BAR
    # ------------------------------------

    def health_bar(self):

        bars = 20

        filled = int(

            (self.health / self.max_health) * bars

        )

        empty = bars - filled

        return "█" * filled + "□" * empty

    # ------------------------------------
    # PLAYER INFO
    # ------------------------------------

    def info(self):

        return {

            "Name": self.name,

            "Health": self.health,

            "Level": self.level,

            "XP": self.xp,

            "Rank": self.rank(),

            "Kills": self.kills,

            "Combo": self.combo,

            "Best Combo": self.best_combo,

            "Accuracy": self.accuracy(),

            "Headshots": self.headshots,

            "Critical Hits": self.critical_hits,

            "Damage": self.damage_dealt,

            "Credits": self.credits,

            "Achievements": self.achievements

        }