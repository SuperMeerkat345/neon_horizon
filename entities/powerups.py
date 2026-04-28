from ursina import *

class PowerUp(Entity):
    def __init__(self, x_pos, speed, type='shield'):
        super().__init__(
            model='icosphere' if type == 'shield' else 'diamond',
            color=color.gold if type == 'shield' else color.azure,
            scale=1.5,
            position=(x_pos, 2, 80)
        )
        self.collider = BoxCollider(self, size=(1.5, 1.5, 1.5))
        self.type = type
        self.speed = speed
        # Add a halo for shields
        if type == 'shield':
            self.halo = Entity(parent=self, model='circle', color=color.white, scale=1.2, rotation_x=90)
        
        self.animate_rotation_y(360, duration=2, loop=True)

    def on_destroy(self):
        if hasattr(self, 'halo'):
            destroy(self.halo)

    def update(self):
        self.z -= self.speed * time.dt
        if self.z < -10:
            destroy(self)
