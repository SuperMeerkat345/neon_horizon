from ursina import *
import random

class Obstacle(Entity):
    def __init__(self, x_pos, speed):
        super().__init__(
            model='diamond',
            color=color.magenta,
            scale=(2, 5, 2),
            position=(x_pos, 2.5, 80),
            collider='box'
        )
        self.speed = speed
        # Crystal core
        self.core = Entity(parent=self, model='diamond', color=color.white, scale=0.6)
        # Glow wireframe
        self.wire = Entity(parent=self, model='diamond', color=color.white, scale=1.1, wireframe=True)

    def on_destroy(self):
        destroy(self.core)
        destroy(self.wire)

    def update(self):
        self.z -= self.speed * time.dt
        if self.z < -10:
            destroy(self)

class MovingObstacle(Obstacle):
    def __init__(self, x_pos, speed):
        super().__init__(x_pos, speed)
        self.model = 'diamond'
        self.color = color.orange
        self.direction = random.choice([-1, 1])
        self.move_speed = random.uniform(3, 6)
        self.rotation_speed = random.uniform(50, 150)

    def update(self):
        self.x += self.direction * self.move_speed * time.dt
        if abs(self.x) > 7.5:
            self.direction *= -1
        
        self.rotation_y += self.rotation_speed * time.dt
        self.rotation_z += self.rotation_speed * 0.5 * time.dt
        super().update()
