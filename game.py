"""
=========================================================
Terminal Assault
Main Game Engine
=========================================================
This file controls the entire game.
"""

import time

from config import WEAPONS

from core.player import Player
from core.enemy import spawn_enemy

from core.combat import (
    player_attack,
    enemy_attack,
)

from core.hud import (
    draw,
    final_statistics,
)

from core.effects import (
    boss_warning,
    mission_complete,
    game_over,
    reload_animation,
    weapon_jammed,
    overheat,
    headshot,
    critical,
    combo,
)

from data.save import (
    create_save,
    update,
)

from utils.clear import clear

from assets.ascii_art import TITLE


class Game:

    def __init__(self):

        create_save()

        self.running = True

        self.player = Player()

        self.enemy_multiplier = 1.0

        self.enemy = spawn_enemy(0)

        self.start_time = time.time()
        
    # ==========================================
    # SPLASH SCREEN
    # ==========================================

    def splash_screen(self):

        clear()

        print(TITLE)

        print()

        print("Welcome to Terminal Assault")

        print()

        input("Press Enter to Start...")


    # ==========================================
    # DIFFICULTY
    # ==========================================

    def choose_difficulty(self):

        clear()

        print("=" * 45)
        print("SELECT DIFFICULTY")
        print("=" * 45)

        print("1. Easy")
        print("2. Normal")
        print("3. Hard")

        choice = input("\nChoice: ")

        if choice == "1":

            self.enemy_multiplier = 0.75

        elif choice == "3":

            self.enemy_multiplier = 1.35

        else:

            self.enemy_multiplier = 1.0


    # ==========================================
    # CREATE ENEMY
    # ==========================================

    def create_enemy(self):

        self.enemy = spawn_enemy(

            self.player.kills

        )

        self.enemy.max_health = int(

            self.enemy.max_health *

            self.enemy_multiplier

        )

        self.enemy.health = self.enemy.max_health

        if self.enemy.is_boss:

            boss_warning()
        
            
    # ==========================================
    # SWITCH WEAPON
    # ==========================================

    def switch_weapon(self, key):

        weapon_map = {

            "1": "Glock",

            "2": "AK-47",

            "3": "M4A1",

            "4": "MP5",

            "5": "Desert Eagle",

            "6": "Sniper"

        }

        if key not in weapon_map:

            return

        weapon = weapon_map[key]

        self.player.unlock_weapon(

            weapon

        )

        self.player.switch_weapon(

            weapon

        )


    # ==========================================
    # RELOAD
    # ==========================================

    def reload(self):

        gun = self.player.current_weapon

        reload_animation(

            gun.reload_speed

        )

        gun.reload()
    
    
    # ==========================================
    # FIRE
    # ==========================================
    def fire(self):
        
        gun = self.player.current_weapon

        if gun.jammed:

            weapon_jammed()

            gun.clear_jam()

            return

        if gun.heat >= 100:

            overheat()

            gun.cool_down()

            return

        result = player_attack(

            self.player,

            self.enemy

        )

        if result.headshot:

            headshot()

        if result.critical:

            critical()

        print()

        print(result.message)

        if result.hit:

            combo(

                self.player.combo

            )

        if result.enemy_killed:

            print()

            print("Enemy Eliminated!")

            time.sleep(1)

            self.create_enemy()

    # ==========================================
    # ENEMY TURN
    # ==========================================

    def enemy_turn(self):

        if not self.enemy.alive():

            return

        damage = enemy_attack(

            self.player,

            self.enemy

        )

        print()

        print(

            f"{self.enemy.name} attacks!"

        )

        print(

            f"You took {damage} damage."

        )

        time.sleep(1)


    # ==========================================
    # UPDATE GAME
    # ==========================================

    def update(self):

        self.player.update_combo()

        self.player.current_weapon.cool_down()

        if not self.player.alive():

            self.running = False


    # ==========================================
    # RENDER
    # ==========================================

    def render(self):

        draw(

            self.player,

            self.enemy

        )


    # ==========================================
    # WEAPON MENU
    # ==========================================

    def weapon_menu(self):

        print()

        print("=" * 40)

        print("WEAPON INVENTORY")

        print("=" * 40)

        print()

        for index, weapon in enumerate(

            WEAPONS.keys(),

            start=1

        ):

            unlocked = "Owned"

            if weapon not in self.player.weapons:

                unlocked = "Locked"

            current = ""

            if self.player.current_weapon.name == weapon:

                current = "< Equipped"

            print(

                f"{index}. {weapon:<15}"

                f"{unlocked:<10}"

                f"{current}"

            )

        print()


    # ==========================================
    # GAME STATUS
    # ==========================================

    def game_status(self):

        print()

        print("=" * 45)

        print("MISSION STATUS")

        print("=" * 45)

        print()

        print(

            f"Player HP : {self.player.health}"

        )

        print(

            f"Enemy HP  : {self.enemy.health}"

        )

        print(

            f"Kills     : {self.player.kills}"

        )

        print(

            f"Level     : {self.player.level}"

        )

        print()

        input("Press Enter...")

    # ==========================================
    # PROCESS INPUT
    # ==========================================

    def process_input(self):
        action = input("\nAction > ").strip().lower()

        print(f"You entered: {action}")

        if action == "f":

            print("Fire selected")

            self.fire()

            if self.enemy.alive():

                self.enemy_turn()

        elif action == "r":
            
            print("Reload selected")

            self.reload()

        elif action in [

            "1",

            "2",

            "3",

            "4",

            "5",

            "6"

        ]:

            self.switch_weapon(action)

        elif action == "w":

            self.weapon_menu()

            input("\nPress Enter...")

        elif action == "s":

            self.game_status()

        elif action == "q":
            
            print("Quit selected")

            self.running = False

        else:

            print()

            print("Invalid Command.")

            time.sleep(1)
            
            
    # ==========================================
    # END GAME
    # ==========================================

    def end_game(self):

        play_time = (

            time.time()

            - self.start_time

        )

        update(

            self.player,

            play_time

        )

        if self.player.alive():

            mission_complete()

        else:

            game_over()

        final_statistics(

            self.player

        )

        print()

        print(

            f"Time Survived : "

            f"{int(play_time)} seconds"

        )

        print()

        input(

            "Press Enter to Exit..."
        )

    # ==========================================
    # MAIN GAME LOOP
    # ==========================================

    def run(self):

        self.splash_screen()

        self.choose_difficulty()

        self.create_enemy()

        while self.running:

            self.render()

            self.process_input()

            input("\nPress Enter to continue...")

            self.update()