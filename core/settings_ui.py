from ursina import *

class SettingsUI(Entity):
    def __init__(self, game_manager):
        super().__init__(parent=camera.ui, enabled=False)
        self.game_manager = game_manager
        
        # Dim background
        self.bg = Entity(parent=self, model='quad', color=color.rgba(0,0,0,180), scale=(2, 2), z=1)
        
        # Menu Container
        self.menu = Entity(parent=self, model='quad', color=color.black, scale=(0.5, 0.7), position=(0,0), border_width=0.02, border_color=color.cyan)
        
        # Glow effect for title
        self.title_glow = Text(text='SYSTEM PAUSED', parent=self.menu, y=0.4, origin=(0,0), scale=2.1, color=color.rgba(0,255,255,50))
        self.title = Text(text='SYSTEM PAUSED', parent=self.menu, y=0.4, origin=(0,0), scale=2, color=color.cyan)
        
        button_config = {'parent': self.menu, 'scale': (0.7, 0.08), 'color': color.rgba(0, 150, 255, 100), 'highlight_color': color.cyan}

        # Audio Toggles
        self.music_btn = Button(
            text='MUSIC: ON', 
            y=0.18, 
            on_click=self.toggle_music,
            **button_config
        )
        
        self.sfx_btn = Button(
            text='SFX: ON', 
            y=0.05, 
            on_click=self.toggle_sfx,
            **button_config
        )
        
        self.help_btn = Button(
            text='OPERATIONAL MANUAL', 
            y=-0.08, 
            on_click=self.show_help,
            **button_config
        )
        
        self.resume_btn = Button(
            text='RESUME SYNC', 
            y=-0.3, 
            color=color.rgba(0, 255, 100, 150),
            highlight_color=color.lime,
            on_click=self.game_manager.toggle_pause,
            parent=self.menu,
            scale=(0.7, 0.1)
        )

        # Help Screen (nested)
        self.help_panel = Entity(parent=self, model='quad', color=color.rgba(0,0,0,250), scale=(0.85, 0.85), enabled=False, z=-2, border_width=0.01, border_color=color.azure)
        self.help_title = Text(text='NEON HORIZON // MISSION LOGS', parent=self.help_panel, y=0.43, origin=(0,0), scale=1.5, color=color.azure, z=-0.1)
        
        self.help_text = Text(
            parent=self.help_panel,
            text='''
<cyan>OBJECTIVE:</cyan> Navigate the neon data-stream and achieve maximum flow.

<azure>CONTROLS:</azure>
- [W,A,S,D] or [ARROWS]: Precise ship maneuvering.
- [L-SHIFT]: Engage Overdrive (Infinite Boost). 
  Multiplies score gain and speed significantly.
- [SPACE]: Discharge Pulse Cannons. 
  Requires Cannon Power-Up. Clears obstacles ahead.

<gold>COLLECTIBLES:</gold>
- <lime>ENERGY GATES:</lime> Maintain your combo chain. Passing through consecutive 
  gates multiplies your score exponentially.
- <yellow>SHIELD NODES:</yellow> Provides one-time protection against impacts.
- <azure>CANNON NODES:</azure> Equips your ship with 30 plasma rounds.

<magenta>HAZARDS:</magenta>
- <magenta>STATIC CRYSTALS:</magenta> Stationary diamond hazards.
- <orange>KINETIC CRYSTALS:</orange> Moving hazards that patrol the lanes.

[ESC] - Toggle System Pause
            '''.strip(),
            origin=(0,0),
            position=(0,0,-0.1),
            scale=1.1
        )
        
        self.close_help_btn = Button(
            text='DISMISS', 
            parent=self.help_panel, 
            y=-0.42, 
            scale=(0.2, 0.05), 
            color=color.dark_gray,
            z=-0.1,
            on_click=lambda: setattr(self.help_panel, 'enabled', False)
        )

    def toggle_music(self):
        self.game_manager.music_enabled = not self.game_manager.music_enabled
        self.music_btn.text = f"MUSIC: {'ON' if self.game_manager.music_enabled else 'OFF'}"
        self.game_manager.bg_music.volume = 1 if self.game_manager.music_enabled else 0

    def toggle_sfx(self):
        self.game_manager.sfx_enabled = not self.game_manager.sfx_enabled
        self.sfx_btn.text = f"SFX: {'ON' if self.game_manager.sfx_enabled else 'OFF'}"
        # Volume logic handled in GameManager by checking this flag

    def show_help(self):
        self.help_panel.enabled = True
