# Asteroids
A Python video game based on the classic 1979 arcade game [Asteroids](https://en.wikipedia.org/wiki/Asteroids_(video_game)), built using *[pygame](https://github.com/pygame/pygame)*.

<p align="center">
    <img src="images/game.png" alt="Alt text" width="400">
</p>

## Requirements

- Python 3.10+
- [Pygame](https://www.pygame.org/)

## Installation

1. Clone the repository:

```bash
git clone https://github.com/pistashios1/asteroids.git
cd your-repo-name
```

2. Install Pygame:

```bash
pip install pygame
```

## Running the Game

```bash
python main.py
```

## Controls
| Key | Action |
| --- | --- |
| `W`   /   `Up (↑)`    | Move forward  |
| `S`   /   `Down (↓)`  | Move backward |
| `A`   /   `Left (←)`  | Rotate left   |
| `D`   /   `Right (→)` | Rotate right  |
| `Space`               | Shoot         |

## Project Structure

```text
.
├── main.py           # Game loop and entry point
├── player.py         # Player ship logic
├── asteroid.py       # Asteroid behavior
├── asteroidfield.py  # Spawns Asteroid objects
├── shot.py           # Projectile behavior
├── constants.py      # Shared game settings
├── logger.py         # Logging
├── circleshape.py    # Base class for game objects
├── images/           
├── constants.py      # Store constants
├── pyproject.toml
├── uv.lock
├── .python-version
└── README.md
```

## Future development

  * Add a scoring system
  * Implement multiple lives and respawning
  * Add an explosion effect for the asteroids
  * Add acceleration to the player movement
  * Make the objects wrap around the screen instead of disappearing
  * Add a background image
  * Create different weapon types
  * Make the asteroids lumpy instead of perfectly round
  * Make the ship have a triangular hitbox instead of a circular one
  * Add a shield power-up
  * Add a speed power-up
  * Add bombs that can be dropped


## Acknowledgements
This project was built in WSL2 as part of the [Build Asteroids using Python and Pygame](https://www.boot.dev/courses/build-asteroids-python) course on [Boot.dev](https://www.boot.dev).
