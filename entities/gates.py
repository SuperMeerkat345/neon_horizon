from ursina import *
import math

class EnergyGate(Entity):
    def __init__(self, x_pos, speed):
        super().__init__(
            position=(x_pos, 4, 100),
            scale=(5, 9, 0.5),
            collider='box'
        )
        self.speed = speed
        # Portal segments
        self.segments = []
        for i in range(8):
            angle = i * 45
            rad = math.radians(angle)
            s = Entity(
                parent=self, 
                model='diamond', 
                color=color.rgba(0, 255, 0, 100), 
                scale=(0.3, 0.3, 2), 
                position=(math.cos(rad)*0.45, math.sin(rad)*0.45, 0),
                rotation_z=angle
            )
            self.segments.append(s)
        
        # Inner glow
        self.glow = Entity(parent=self, model='quad', color=color.rgba(0, 255, 0, 0.5), scale=(0.8, 0.8, 1))

    def on_destroy(self):
        for s in self.segments:
            destroy(s)
        destroy(self.glow)

    def update(self):
        self.z -= self.speed * time.dt
        self.glow.scale = (0.8 + math.sin(time.time()*10)*0.05, 0.8 + math.sin(time.time()*10)*0.05, 1)
        if self.z < -10:
            destroy(self)
