from ursina import *
import math
import time as python_time

class Sun(Entity):
    def __init__(self):
        super().__init__()
        # Background disc
        Entity(model='circle', color=color.black, scale=32, position=(0, 5, 151), parent=self)
        for i in range(15):
            t = i / 15
            sun_color = color.rgba(int(255 * (1 - t) + 255 * t), int(0 * (1 - t) + 255 * t), 0, 255)
            Entity(model='quad', color=sun_color, scale=(30, 0.5, 1), position=(0, 5 - 10 + i*1.5, 150), parent=self)

class Environment(Entity):
    def __init__(self):
        super().__init__()
        # Increased width to 1000 to cover all mountain positions
        self.floor_1 = Entity(parent=self, model='plane', texture='white_cube', color=color.black, scale=(1000, 1, 150), position=(0, -0.1, 75))
        self.floor_2 = Entity(parent=self, model='plane', texture='white_cube', color=color.black, scale=(1000, 1, 150), position=(0, -0.1, 225))
        
        self.grid_parent = Entity(parent=self)
        for i in range(-15, 16):
            Entity(parent=self.grid_parent, model='cube', color=color.cyan, scale=(0.1, 0.05, 300), position=(i*3, 0.02, 100))
        for i in range(20):
            Entity(parent=self.grid_parent, model='cube', color=color.cyan, scale=(100, 0.05, 0.1), position=(0, 0.02, i*15))

    def update_environment(self, game_speed, dt):
        # Recycle Floors
        self.floor_1.z -= game_speed * dt
        self.floor_2.z -= game_speed * dt
        if self.floor_1.z < -75: self.floor_1.z += 300
        if self.floor_2.z < -75: self.floor_2.z += 300
        
        # Recycle Grid
        self.grid_parent.z -= game_speed * dt
        if self.grid_parent.z < -15: self.grid_parent.z += 15

        # Unified Pulse (Smoothly oscillate between Blue and Purple)
        # Using a slower, more deliberate oscillation
        t = python_time.time() * 0.8
        pulse = (math.sin(t) + 1) / 2
        
        # Use Ursina's global lerp for smooth transition
        # color.blue and color.magenta (a vibrant purple)
        current_color = lerp(color.blue, color.magenta, pulse)
        
        for line in self.grid_parent.children:
            line.color = current_color
