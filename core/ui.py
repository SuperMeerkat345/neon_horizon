from ursina import *

class GameUI(Entity):
    def __init__(self, highscore, game_manager):
        super().__init__(parent=camera.ui)
        self.game_manager = game_manager
        self.score_text = Text(text='FLOW: 0', x=-0.45, y=0.45, scale=1.5, color=color.cyan, parent=self)
        self.highscore_text = Text(text=f'RECORD: {highscore}', x=-0.45, y=0.4, scale=1.2, color=color.gray, parent=self)
        self.combo_text = Text(text='', x=0.3, y=0.45, scale=2, color=color.lime, parent=self)
        
        self.pause_btn = Button(
            text='||', 
            color=color.azure, 
            scale=(0.05, 0.05), 
            position=(-0.46, 0.33), 
            parent=self,
            on_click=self.game_manager.toggle_pause
        )

    def update_combo(self, combo):
        if combo > 1:
            self.combo_text.text = f'X{combo}'
            self.combo_text.scale = 2.5
            self.combo_text.animate_scale(2, duration=0.2)
        else:
            self.combo_text.text = ''

    def update_score(self, score, status_msg=""):
        self.score_text.text = f'FLOW: {int(score)}{status_msg}'

    def show_game_over(self):
        Text(text='CONNECTION SEVERED\n[R] TO RE-SYNC', origin=(0,0), scale=3, color=color.red, background=True)

    def flash_score(self, col):
        old_color = self.score_text.color
        self.score_text.color = col
        invoke(setattr, self.score_text, 'color', old_color, delay=0.5)
