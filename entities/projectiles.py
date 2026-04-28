from ursina import *
from entities.obstacles import Obstacle, MovingObstacle

class Projectile(Entity):
    def __init__(self, position, speed):
        super().__init__(
            model='sphere',
            color=color.cyan,
            scale=1.5,
            position=position,
            collider='sphere'
        )
        self.speed = speed + 100

    def update(self):
        distance = self.speed * time.dt
        # Use boxcast for a thicker detection volume
        hit_info = boxcast(self.world_position, self.forward, distance=distance, thickness=(1.5, 1.5), ignore=(self, ))
        
        self.z += distance
        if self.z > 200:
            destroy(self)
        
        if hit_info.hit and isinstance(hit_info.entity, (Obstacle, MovingObstacle)):
            from entities.environment import Debris
            from core.game import GameManager
            gm = next((e for e in scene.entities if isinstance(e, GameManager)), None)
            if gm and gm.sfx_enabled:
                s = Audio('assets/audio/crystal_breaking.mp3')
                destroy(s, delay=1)
            pos = hit_info.entity.position
            col = hit_info.entity.color
            for i in range(8):
                Debris(pos, col=col)
            destroy(hit_info.entity)
            destroy(self)
