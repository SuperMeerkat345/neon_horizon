from ursina import *
from core.game import GameManager

# --- Initialize Ursina ---
app = Ursina()

# --- Configuration ---
window.title = "NEON HORIZON // ULTRA"
window.borderless = False
window.exit_button.visible = False
window.fps_counter.enabled = True
window.color = color.black

# --- Start Game Manager ---
# The GameManager handles scene setup, UI, spawning, and logic
game = GameManager()

app.run()
