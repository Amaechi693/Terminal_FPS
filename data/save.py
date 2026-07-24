"""
Save System

Handles:

- Saving statistics
- Loading statistics
- Creating save files
- Resetting saves
"""

import json
import os

from config import SAVE_FILE


# =====================================
# DEFAULT DATA
# =====================================

DEFAULT_DATA = {

    "games_played": 0,

    "wins": 0,

    "losses": 0,

    "highest_level": 1,

    "highest_rank": "Recruit",

    "highest_combo": 0,

    "highest_accuracy": 0,

    "highest_damage": 0,

    "most_kills": 0,

    "headshots": 0,

    "critical_hits": 0,

    "shots_fired": 0,

    "shots_hit": 0,

    "credits": 0,

    "xp": 0,

    "play_time": 0

}

def create_save():

    folder = os.path.dirname(SAVE_FILE)

    if not os.path.exists(folder):

        os.makedirs(folder)

    if not os.path.exists(SAVE_FILE):

        with open(SAVE_FILE, "w") as file:

            json.dump(

                DEFAULT_DATA,

                file,

                indent=4

            )
            
            
def load():

    create_save()

    with open(SAVE_FILE, "r") as file:

        return json.load(file)    
    

def save(data):

    with open(SAVE_FILE, "w") as file:

        json.dump(

            data,

            file,

            indent=4

        )

def reset():

    save(DEFAULT_DATA.copy())

def update(player, play_time):

    data = load()

    data["games_played"] += 1

    if player.alive():

        data["wins"] += 1

    else:

        data["losses"] += 1

    data["play_time"] += int(play_time)

    data["credits"] += player.credits

    data["xp"] += player.xp

    data["shots_fired"] += player.shots_fired

    data["shots_hit"] += player.shots_hit

    data["headshots"] += player.headshots

    data["critical_hits"] += player.critical_hits

    if player.kills > data["most_kills"]:

        data["most_kills"] = player.kills

    if player.level > data["highest_level"]:

        data["highest_level"] = player.level

    if player.best_combo > data["highest_combo"]:

        data["highest_combo"] = player.best_combo

    if player.accuracy() > data["highest_accuracy"]:

        data["highest_accuracy"] = player.accuracy()

    if player.damage_dealt > data["highest_damage"]:

        data["highest_damage"] = player.damage_dealt

    data["highest_rank"] = player.rank()

    save(data)
    
    
def display():

    data = load()

    print()

    print("=" * 40)

    print("LIFETIME STATISTICS")

    print("=" * 40)

    for key, value in data.items():

        title = key.replace("_", " ").title()

        print(f"{title:<20}: {value}")

    print("=" * 40)