# 🎮 Terminal Assault

A terminal based FPS survival game built with Python.

Terminal Assault is a console shooter that combines weapon management, combat mechanics, enemy AI, progression, and persistent statistics into a modular software engineering project. The game demonstrates object-oriented programming, file management, modular architecture, and game logic without relying on external game engines.

---

## Features

### Combat System
- Multiple weapons
- Random damage system
- Critical hits
- Headshots
- Miss chance
- Enemy dodge mechanics
- Combo multiplier
- Heat/overheating system
- Weapon jamming
- Reload system

### Player System
- XP and leveling
- Military ranking system
- Credits
- Health management
- Accuracy tracking
- Kill tracking
- Damage statistics
- Achievement system

### Enemy System
- Multiple enemy types
- Dynamic enemy spawning
- Boss enemies
- Increasing difficulty

### HUD
- Live player statistics
- Health bar
- Ammo display
- Heat meter
- Enemy information
- Achievement display
- Combat statistics

### Save System
- Persistent player statistics
- Lifetime achievements
- Total play time
- Credits
- Wins/Losses
- Highest level
- Best combo
- Accuracy records

---

## Project Structure

```text
Terminal_FPS/
│
├── main.py
├── game.py
├── config.py
├── README.md
│
├── assets/
│   ├── ascii_art.py
│   └── messages.py
│
├── core/
│   ├── combat.py
│   ├── effects.py
│   ├── enemy.py
│   ├── gun.py
│   ├── hud.py
│   └── player.py
│
├── data/
│   └── save.py
│
├── saves/
│   └── stats.json
│
└── utils/
    ├── clear.py
    ├── loading.py
    └── sounds.py
```

---

## Technologies Used

- Python 3
- Object-Oriented Programming (OOP)
- JSON
- File Handling
- Random Module
- Time Module

---

## Installation

Clone the repository.

```bash
git clone https://github.com/yourusername/terminal-fps.git
```

Move into the project folder.

```bash
cd terminal-fps
```

Run the game.

```bash
python main.py
```

---

## Controls

| Key | Action |
|------|--------|
| F | Fire |
| R | Reload |
| 1 | Glock |
| 2 | AK-47 |
| 3 | M4A1 |
| 4 | MP5 |
| 5 | Desert Eagle |
| 6 | Sniper |
| Q | Quit |

---

## Current Mechanics

- Dynamic combat
- XP progression
- Ranking system
- Weapon switching
- Heat management
- Random critical hits
- Random headshots
- Enemy AI
- Statistics tracking
- Save system

---

## Future Improvements

The following features are planned for future releases:

### Gameplay
- Weapon shop
- Health packs
- Armor system
- Grenades
- Explosive barrels
- Melee attacks
- Weapon attachments
- Daily challenges
- Mission objectives
- Endless survival mode
- Story mode
- Difficulty presets
- Checkpoints

### Enemies
- Snipers
- Medics
- Heavy armored enemies
- Shield enemies
- Suicide enemies
- Flying drones
- Elite bosses
- Smarter enemy AI

### Weapons
- Shotguns
- Rocket launcher
- SMGs
- Light machine guns
- Burst rifles
- Dual pistols
- Unlockable legendary weapons

### Visual Improvements
- ANSI color support
- Better HUD
- ASCII animations
- Muzzle flash effects
- Explosion effects
- Bloodless hit effects
- Animated boss warnings

### Audio
- Gunshot sounds
- Reload sounds
- Hit markers
- Background music
- Boss music
- Menu sounds

### Systems
- Save multiple profiles
- Settings menu
- Key rebinding
- Weapon upgrades
- Skill tree
- Inventory system
- Economy/shop
- Leaderboard
- High scores
- Statistics dashboard

### Multiplayer Ideas
- LAN multiplayer
- Online co-op
- PvP battles
- Spectator mode

---

## Learning Outcomes

This project demonstrates practical experience with:

- Object-Oriented Programming
- Modular software architecture
- Game loop implementation
- Python package organization
- File persistence using JSON
- Combat system design
- State management
- Input handling
- Software debugging
- Clean project structure

---

## Author

Amaechi Eze Godgift

Software Engineering Student | Aspiring backend(python) developer

---

## License

This project is intended for educational and portfolio purposes.

## Screenshots

## Main Menu

<h2 align="center">Terminal FPS</h2>

<p align="center">
    <img src="screenshots/main_menu.png" width="900">
</p>

