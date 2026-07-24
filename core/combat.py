"""
Combat Engine

Handles:
- Shooting
- Misses
- Enemy dodge
- Critical hits
- Headshots
- Combo bonus
- Rewards
"""

import random

from config import (
    MISS_CHANCE,
    CRITICAL_CHANCE,
    HEADSHOT_CHANCE,
)

from assets.messages import (
    headshot,
    critical,
    miss,
)


# ----------------------------------------
# RESULT
# ----------------------------------------

class CombatResult:

    def __init__(self):

        self.hit = False

        self.missed = False

        self.enemy_dodged = False

        self.headshot = False

        self.critical = False

        self.damage = 0

        self.enemy_killed = False

        self.message = ""


# ----------------------------------------
# DAMAGE MULTIPLIER
# ----------------------------------------

def combo_multiplier(combo):

    """
    Every 5 combo increases damage slightly.
    """

    bonus = combo // 5

    return 1 + (bonus * 0.10)


# ----------------------------------------
# PLAYER ATTACK
# ----------------------------------------

def player_attack(player, enemy):

    result = CombatResult()

    gun = player.current_weapon

    damage = gun.shoot()

    player.fired()

    if damage is None:

        result.message = "Cannot fire."

        return result

    # ---------------------------
    # MISS
    # ---------------------------

    if random.randint(1, 100) <= MISS_CHANCE:

        result.missed = True

        result.message = miss()

        return result

    # ---------------------------
    # DODGE
    # ---------------------------

    if enemy.dodge_attack():

        result.enemy_dodged = True

        result.message = f"{enemy.name} dodged!"

        return result

    # ---------------------------
    # CRITICAL
    # ---------------------------

    if random.randint(1, 100) <= CRITICAL_CHANCE:

        result.critical = True

        damage *= 2

        player.add_critical()

    # ---------------------------
    # HEADSHOT
    # ---------------------------

    if random.randint(1, 100) <= HEADSHOT_CHANCE:

        result.headshot = True

        damage *= 2

        player.add_headshot()

    # ---------------------------
    # COMBO BONUS
    # ---------------------------

    damage *= combo_multiplier(player.combo)

    damage = int(damage)

    # ---------------------------
    # APPLY DAMAGE
    # ---------------------------

    enemy.take_damage(damage)

    player.hit(damage)

    result.hit = True

    result.damage = damage

    # ---------------------------
    # KILL
    # ---------------------------

    if not enemy.alive():

        result.enemy_killed = True

        player.add_kill()

        player.gain_xp(enemy.reward_xp)

        player.credits += enemy.reward_credits

        player.check_achievements()

    # ---------------------------
    # MESSAGE
    # ---------------------------

    text = []

    if result.headshot:

        text.append(headshot())

    if result.critical:

        text.append(critical())

    text.append(f"Damage: {damage}")

    result.message = " | ".join(text)

    return result


# ----------------------------------------
# ENEMY ATTACK
# ----------------------------------------

def enemy_attack(player, enemy):

    if not enemy.alive():

        return 0

    damage = enemy.attack()

    player.take_damage(damage)

    return damage