# NEON HORIZON // DEVELOPER GUIDE

Welcome to the **Neon Horizon** codebase. This project is built using the **Ursina Engine** and is organized into modular components for easy expansion.

## Project Structure

### `/` (Root)
- `neon_horizon.py`: The entry point of the game. Initializes the engine and starts the `GameManager`.
- `run_game.sh`: A shell script to quickly launch the game.
- `highscore.txt`: A simple text file that persists the highest score.

### `/assets/audio`
- `background.mp3`: Main background music track.
- `blaster.mp3`: Sound effect for firing cannons.
- `power_up.mp3`: Sound effect for picking up items.
- `crystal_breaking.mp3`: Sound effect for destroying obstacles.
- `power_off.mp3`: Sound effect played on player death.
- `rocket_engine.mp3`: Loopable booster sound (restricted to first 7 seconds).
- `green-portal.mp3`: Sound effect for passing through energy gates.

### `/core` (Systems & Managers)
- `game.py`: Contains the `GameManager` class. This is the "brain" of the game, handling spawning, collision logic, and game state transitions.
- `scene.py`: Manages the background assets like the `Sun`, `Environment` (floors), and the animated `Grid`.
- `ui.py`: Handles the HUD, including score displays and the game-over screen.
- `settings_ui.py`: Manages the pause menu, audio toggles, and help screen.
- `highscore.py`: Utility functions for loading and saving the record.

### `/entities` (Game Objects)
- `player.py`: The player's ship, steering logic, and weapon systems.
- `obstacles.py`: Diamond-shaped hazards and their moving variants.
- `gates.py`: Energy gates that provide score bonuses.
- `powerups.py`: Shields and Cannon upgrades.
- `environment.py`: Distant mountains and speed particles.
- `projectiles.py`: Laser shots fired by the player.

## How to Expand

### Adding a New Obstacle
1. Create a new class in `entities/obstacles.py` or a new file in `/entities`.
2. Inherit from `Entity` (or `Obstacle`).
3. Update `GameManager.spawn_entities` in `core/game.py` to include your new entity in the spawn pool.

### Adding a New Power-Up
1. Define the power-up in `entities/powerups.py`.
2. Handle the collision effect in `GameManager.check_collisions` within `core/game.py`.

### Changing Visuals
- To modify the background or grid, look at `core/scene.py`.
- To adjust the UI layout, check `core/ui.py`.

### Changing the Music
- Replace the MP3 files in the `assets/audio/` directory.
- Update the filenames in `GameManager.__init__` (for music/global SFX) or `entities/projectiles.py` (for specific SFX) if they change.

## Technical Notes
- **Coordinates:** The game uses a Z-axis focused movement (everything moves towards negative Z).
- **Collisions:** The player uses `player.intersects()` for high-frequency collision detection.
- **UI Space:** The UI uses normalized coordinates from -0.5 to 0.5.
- **Audio:** Audio assets are stored in `assets/audio/`. Background music is handled by `GameManager` using Ursina's `Audio` class, while specific SFX are triggered during events (shooting, collisions).
- **Booster:** The booster is infinite and can be activated by holding 'Shift'. It provides a speed and score multiplier.
- **Pause System:** Pressing 'ESC' or the '||' button toggles the pause state. This stops the game simulation and brings up the settings menu.
