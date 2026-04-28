from ursina import *

class Player(Entity):
    def __init__(self):
        super().__init__()
        # Composite Model
        self.body = Entity(parent=self, model='cube', color=color.cyan, scale=(1.2, 0.4, 3.5), position=(0,0.4,0))
        self.cabin = Entity(parent=self, model='cube', color=color.black66, scale=(0.8, 0.5, 1.2), position=(0,0.8,-0.2))
        
        # Wings
        self.l_wing = Entity(parent=self, model='cube', color=color.cyan, scale=(2.5, 0.1, 1.5), position=(-1.2, 0.4, -0.5), rotation=(0, 0, 15))
        self.r_wing = Entity(parent=self, model='cube', color=color.cyan, scale=(2.5, 0.1, 1.5), position=(1.2, 0.4, -0.5), rotation=(0, 0, -15))
        
        # Thrusters
        self.l_thruster = Entity(parent=self, model='cube', color=color.yellow, scale=(0.4, 0.4, 0.8), position=(-0.6, 0.4, -1.8))
        self.r_thruster = Entity(parent=self, model='cube', color=color.yellow, scale=(0.4, 0.4, 0.8), position=(0.6, 0.4, -1.8))
        self.l_glow = Entity(parent=self.l_thruster, model='sphere', color=color.orange, scale=1.5, position=(0,0,-0.5))
        self.r_glow = Entity(parent=self.r_thruster, model='sphere', color=color.orange, scale=1.5, position=(0,0,-0.5))
        
        # Boost Fire
        self.l_boost_fire = Entity(parent=self.l_thruster, model='cube', color=color.cyan, scale=(0.4, 0.4, 4), position=(0,0,-2), enabled=False)
        self.r_boost_fire = Entity(parent=self.r_thruster, model='cube', color=color.cyan, scale=(0.4, 0.4, 4), position=(0,0,-2), enabled=False)
        
        # Shield Visual
        self.shield_vis = Entity(
            parent=self, 
            model='sphere', 
            color=color.rgba(255, 255, 0, 0.5), 
            scale=5, 
            enabled=False,
            double_sided=True
        )
        
        self.collider = BoxCollider(self, center=(0, 1.5, 0), size=(1.2, 4, 3.5))
        self.velocity = 0
        self.acceleration = 40
        self.friction = 5
        self.max_x = 7.5
        
        self.has_shield = False
        self.has_cannons = False
        self.cannon_timer = 0
        self.bullets = 0

    def fire(self, game_speed):
        if self.has_cannons and self.bullets > 0:
            from entities.projectiles import Projectile
            Projectile(position=self.position + (0, 0.5, 4), speed=game_speed)
            self.bullets -= 1
            if self.bullets <= 0:
                self.has_cannons = False

    def update(self):
        # Steering with Momentum
        steer = (held_keys['d'] or held_keys['right arrow']) - (held_keys['a'] or held_keys['left arrow'])
        
        if steer != 0:
            self.velocity += steer * self.acceleration * time.dt
        else:
            # Friction/Damping
            if abs(self.velocity) > 0.1:
                self.velocity -= (self.velocity / abs(self.velocity)) * self.friction * time.dt
            else:
                self.velocity = 0
        
        # Clamp Velocity
        self.velocity = clamp(self.velocity, -15, 15)
        self.x += self.velocity * time.dt
        self.x = clamp(self.x, -self.max_x, self.max_x)
