"""
HUD System

Responsible for rendering everything the player sees.
"""

from utils.clear import clear
from core.effects import progress_bar


WIDTH = 60


# =====================================
# HELPERS
# =====================================

def line():

    print("=" * WIDTH)


def title(text):

    line()

    print(text.center(WIDTH))

    line()


# =====================================
# PLAYER
# =====================================

def draw_player(player):

    info = player.info()

    print(f"Player  : {info['Name']}")
    print(f"Rank    : {info['Rank']}")
    print(f"Level   : {info['Level']}")
    print(f"XP      : {info['XP']}")
    print(f"Credits : {info['Credits']}")

    print()

    hp = progress_bar(
        player.health,
        player.max_health
    )

    percent = int(
        (player.health / player.max_health) * 100
    )

    print(f"Health  : {hp} {percent}%")

    print()


# =====================================
# WEAPON
# =====================================

def draw_weapon(player):

    gun = player.current_weapon

    ammo_bar = gun.ammo_bar()

    heat_bar = gun.heat_bar()

    print(f"Weapon  : {gun.name}")
    print(f"Ammo    : {ammo_bar}")
    print(f"         {gun.ammo}/{gun.magazine_size}")

    print()

    print(f"Heat    : {heat_bar}")
    print(f"         {gun.heat}/{100}")

    print()

    if gun.jammed:

        print("STATUS  : JAMMED")

    elif gun.heat >= 100:

        print("STATUS  : OVERHEATED")

    else:

        print("STATUS  : READY")

    print()


# =====================================
# ENEMY
# =====================================

def draw_enemy(enemy):

    if enemy is None:

        print("Enemy : None")

        return

    info = enemy.info()

    hp = progress_bar(

        enemy.health,

        enemy.max_health

    )

    print(f"Enemy   : {info['Name']}")

    print(f"Type    : {info['Type']}")

    if info["Boss"]:

        print("Boss    : YES")

    print()

    print(f"HP      : {hp}")

    print(f"         {enemy.health}/{enemy.max_health}")

    print()


# =====================================
# STATISTICS
# =====================================

def draw_statistics(player):

    info = player.info()

    print("Statistics")

    print("-" * WIDTH)

    print(f"Kills        : {info['Kills']}")

    print(f"Combo        : x{info['Combo']}")

    print(f"Best Combo   : x{info['Best Combo']}")

    print(f"Accuracy     : {info['Accuracy']}%")

    print(f"Headshots    : {info['Headshots']}")

    print(f"Criticals    : {info['Critical Hits']}")

    print(f"Damage       : {info['Damage']}")

    print()


# =====================================
# ACHIEVEMENTS
# =====================================

def draw_achievements(player):

    print("Achievements")

    print("-" * WIDTH)

    achievements = player.achievements

    if not achievements:

        print("None")

        print()

        return

    for achievement in achievements:

        print(f"🏆 {achievement}")

    print()


# =====================================
# CONTROLS
# =====================================

def draw_controls():

    line()

    print("[F] Fire")

    print("[R] Reload")

    print("[1] Glock")

    print("[2] AK-47")

    print("[3] M4A1")

    print("[4] MP5")

    print("[5] Desert Eagle")

    print("[6] Sniper")

    print("[Q] Quit")

    line()


# =====================================
# MAIN HUD
# =====================================

def draw(player, enemy):

    clear()

    title("TERMINAL ASSAULT")

    draw_player(player)

    draw_weapon(player)

    draw_enemy(enemy)

    draw_statistics(player)

    draw_achievements(player)

    draw_controls()


# =====================================
# GAME OVER
# =====================================

def final_statistics(player):

    clear()

    title("MISSION REPORT")

    draw_statistics(player)

    draw_achievements(player)

    print(f"Final Rank : {player.rank()}")

    print(f"Final Level: {player.level}")

    print(f"Credits    : {player.credits}")

    line()