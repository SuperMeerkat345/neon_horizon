from ursina import *
import random

class Mountain(Entity):
    def __init__(self, x_pos, speed):
        # Define a simple pyramid mesh
        m_verts = [(0,1,0), (-0.5,0,-0.5), (0.5,0,-0.5), (0.5,0,0.5), (-0.5,0,0.5)]
        m_tris = [(0,1,2), (0,2,3), (0,3,4), (0,4,1), (1,3,2), (1,4,3)]
        
        super().__init__(
            model=Mesh(vertices=m_verts, triangles=m_tris),
            color=color.dark_gray,
            scale=(random.uniform(15, 25), random.uniform(20, 40), random.uniform(15, 25)),
            position=(x_pos, 0, 200)
        )
        self.speed = speed
        self.wire = Entity(parent=self, model=Mesh(vertices=m_verts, triangles=m_tris, mode='line'), 
                          color=color.magenta, scale=1.01)

    def on_destroy(self):
        if hasattr(self, 'wire'):
            destroy(self.wire)

    def update(self):
        self.z -= self.speed * time.dt
        if self.z < -20:
            destroy(self)

class SpeedParticle(Entity):
    def __init__(self):
        super().__init__(
            model='sphere',
            color=color.white,
            scale=0.1,
            position=(random.uniform(-30, 30), random.uniform(0, 20), 150)
        )
    def update(self):
        self.z -= 100 * time.dt
        if self.z < -5:
            destroy(self)

class Debris(Entity):
    def __init__(self, position, col=color.magenta):
        super().__init__(
            model='cube',
            color=col,
            position=position,
            scale=random.uniform(0.1, 0.4),
            rotation=(random.randint(0,360), random.randint(0,360), random.randint(0,360))
        )
        self.direction = Vec3(random.uniform(-1,1), random.uniform(-1,1), random.uniform(-1,1)).normalized()
        self.speed = random.uniform(5, 15)
        self.lifetime = 0.5
        destroy(self, delay=self.lifetime)

    def update(self):
        self.position += self.direction * self.speed * time.dt
        self.scale *= 0.95

