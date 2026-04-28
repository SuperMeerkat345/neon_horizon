from ursina import *
import random
import os
import sys

from entities.player import Player
from entities.environment import Mountain, SpeedParticle
from entities.obstacles import Obstacle, MovingObstacle
from entities.gates import EnergyGate
from entities.powerups import PowerUp
from core.highscore import load_highscore, save_highscore
from core.scene import Sun, Environment
from core.ui import GameUI
from core.settings_ui import SettingsUI

class GameManager(Entity):
    def __init__(self):
        super().__init__()
        self.highscore = load_highscore()
        self.ui = GameUI(self.highscore, self)
        self.settings_ui = SettingsUI(self)
        self.sun = Sun()
        self.env = Environment()
        self.player = Player()
        
        self.score = 0
        self.game_speed = 35
        self.game_over = False
        self.paused = False
        self.spawn_timer = 0
        self.mountain_timer = 0
        self.combo = 0
        self.combo_timer = 0
        
        # Audio Settings
        self.music_enabled = True
        self.sfx_enabled = True
        
        # Audio
        self.bg_music = Audio('assets/audio/background.mp3', loop=True, autoplay=True)
        self.power_up_sound = Audio('assets/audio/power_up.mp3', autoplay=False)
        self.blaster_sound = Audio('assets/audio/blaster.mp3', autoplay=False)
        self.death_sound = Audio('assets/audio/power_off.mp3', autoplay=False)
        self.rocket_sound = Audio('assets/audio/rocket_engine.mp3', autoplay=False, loop=True)
        self.portal_sound = Audio('assets/audio/green-portal.mp3', autoplay=False)
        
        camera.position = (0, 4, -12)
        camera.rotation_x = 10

    def toggle_pause(self):
        if self.game_over: return
        self.paused = not self.paused
        self.settings_ui.enabled = self.paused
        application.paused = self.paused
        mouse.visible = self.paused
        mouse.locked = not self.paused
        if self.paused:
            self.rocket_sound.stop()

    def update(self):
        if held_keys['escape']:
            # Use a small cooldown or check if key was just pressed to avoid flickering
            if not hasattr(self, '_esc_pressed'): self._esc_pressed = False
            if not self._esc_pressed:
                self.toggle_pause()
                self._esc_pressed = True
        else:
            self._esc_pressed = False

        if self.paused: return

        if self.game_over:
            if held_keys['r']:
                os.execl(sys.executable, sys.executable, *sys.argv)
            return

        dt = time.dt
        
        # Infinite Boost Mechanic
        can_boost = held_keys['shift']
        
        if can_boost:
            if self.sfx_enabled:
                if not self.rocket_sound.playing:
                    self.rocket_sound.play()
                if self.rocket_sound.time >= 7:
                    self.rocket_sound.time = 0
            else:
                if self.rocket_sound.playing:
                    self.rocket_sound.stop()
            
            self.player.l_boost_fire.enabled = True
            self.player.r_boost_fire.enabled = True
            # Flicker effect
            self.player.l_boost_fire.scale_z = 4 + random.uniform(-0.5, 0.5)
            self.player.r_boost_fire.scale_z = 4 + random.uniform(-0.5, 0.5)
        else:
            if self.rocket_sound.playing:
                self.rocket_sound.stop()
            self.player.l_boost_fire.enabled = False
            self.player.r_boost_fire.enabled = False
        
        target_speed = self.game_speed * (1.6 if can_boost else 1.0)
        actual_speed = lerp(self.game_speed, target_speed, 0.1)
        
        self.score += dt * 150 * (2.5 if can_boost else 1) * (1 + (self.combo * 0.2))
        
        # Capped Speed Progression
        if self.game_speed < 120:
            self.game_speed += dt * 0.6
        
        # Camera FX
        target_fov = 90 + (actual_speed * 0.15) + (15 if can_boost else 0)
        camera.fov = lerp(camera.fov, target_fov, 0.1)
        camera.rotation_z = -self.player.velocity * 0.8
        camera.x = self.player.x * 0.1

        # Environment
        self.env.update_environment(actual_speed, dt)
        
        # Combo Logic
        if self.combo_timer > 0:
            self.combo_timer -= dt
            if self.combo_timer <= 0:
                self.combo = 0
                self.ui.update_combo(0)

        if random.random() > (0.6 if can_boost else 0.8):
            SpeedParticle()

        # Spawning
        self.spawn_timer += dt
        if self.spawn_timer > max(0.15, 1.2 - (self.score / 8000)):
            self.spawn_entities(actual_speed)
            self.spawn_timer = 0

        self.mountain_timer += dt
        if self.mountain_timer > 0.5:
            side = random.choice([-1, 1])
            Mountain(side * random.uniform(30, 60), actual_speed)
            self.mountain_timer = 0

        # Player Mechanics (Shooting)
        self.handle_shooting(dt, actual_speed)

        # UI Update
        status_msg = ""
        if can_boost: status_msg += " [BOOST]"
        if self.player.has_shield: status_msg += " [SHIELD]"
        if self.player.has_cannons: status_msg += f" [AMMO:{self.player.bullets}]"
        self.ui.update_score(self.score, status_msg)

        # Collisions
        self.check_collisions()

    def spawn_entities(self, actual_speed):
        r = random.random()
        if r < 0.6:
            Obstacle(random.uniform(-7, 7), actual_speed)
        elif r < 0.8:
            MovingObstacle(random.uniform(-7, 7), actual_speed)
        elif r < 0.9:
            EnergyGate(random.uniform(-5, 5), actual_speed)
        else:
            p_type = 'shield' if random.random() > 0.5 else 'cannon'
            PowerUp(random.uniform(-7, 7), actual_speed, type=p_type)

    def handle_shooting(self, dt, actual_speed):
        if self.player.has_cannons:
            if held_keys['space']:
                if not hasattr(self.player, 'last_fire'): self.player.last_fire = 0
                if time.time() - self.player.last_fire > 0.2:
                    self.player.fire(actual_speed)
                    if self.sfx_enabled: self.blaster_sound.play()
                    self.player.last_fire = time.time()

    def check_collisions(self):
        hit_info = self.player.intersects()
        if hit_info.hit:
            from entities.projectiles import Projectile
            from entities.environment import Debris
            if isinstance(hit_info.entity, Projectile):
                return
            
            if isinstance(hit_info.entity, EnergyGate):
                # Combo multiplier
                self.combo += 1
                self.combo_timer = 2.0 # 2 seconds to hit next gate
                self.ui.update_combo(self.combo)
                if self.sfx_enabled: self.portal_sound.play()
                
                self.score += 1000 * self.combo
                pos = hit_info.entity.position # Capture before destroy
                destroy(hit_info.entity)
                self.ui.flash_score(color.lime)
                camera.shake(duration=0.2, magnitude=0.5)
                # Gate Debris
                for i in range(12):
                    Debris(pos, col=color.lime)
            
            elif isinstance(hit_info.entity, PowerUp):
                # Capture properties before destruction
                pos = hit_info.entity.position
                col = hit_info.entity.color
                if self.sfx_enabled: self.power_up_sound.play()
                
                if hit_info.entity.type == 'shield':
                    self.player.has_shield = True
                    self.player.shield_vis.enabled = True
                    self.ui.flash_score(color.gold)
                else:
                    self.player.has_cannons = True
                    self.player.bullets = 30 # Bullet Cap
                    self.ui.flash_score(color.azure)
                
                destroy(hit_info.entity)
                # Powerup Debris
                for i in range(8):
                    Debris(pos, col=col)
            
            elif self.player.has_shield:
                # Capture properties before destruction
                pos = hit_info.entity.position
                col = hit_info.entity.color
                
                self.player.has_shield = False
                self.player.shield_vis.enabled = False
                # Crash Debris
                for i in range(15):
                    Debris(pos, col=col)
                destroy(hit_info.entity)
                camera.shake(duration=0.3, magnitude=1)
                self.ui.flash_score(color.white)
            
            else:
                # Explosion at player position
                for i in range(25):
                    Debris(self.player.position, col=color.red)
                self.end_game()

    def end_game(self):
        self.game_over = True
        self.bg_music.fade_out(duration=1)
        if self.sfx_enabled: self.death_sound.play()
        self.rocket_sound.stop()
        
        # Entity Debugger
        print("--- SCENE ENTITY DEBUG ---")
        from collections import Counter
        counts = Counter([e.__class__.__name__ for e in scene.entities])
        for name, count in counts.most_common():
            print(f"{name}: {count}")
            
        entity_parents = Counter([e.parent.__class__.__name__ if e.parent else "None" for e in scene.entities if e.__class__.__name__ == "Entity"])
        print("Generic Entity Parents:")
        for parent, count in entity_parents.most_common():
            print(f"  - Parent {parent}: {count}")
            
        print(f"TOTAL ENTITIES: {len(scene.entities)}")
        print("--------------------------")
        
        if self.score > self.highscore:
            save_highscore(int(self.score))
        self.player.body.color = color.red
        self.ui.show_game_over()
        camera.shake(duration=0.5, magnitude=2)
