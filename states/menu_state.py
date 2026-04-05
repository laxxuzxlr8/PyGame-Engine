import pygame
from core.state import State
from ui.ui_manager import UIManager
from ui.button import Button


class MenuState(State):
    def __init__(self, game):
        self.game = game
        self.ui = UIManager()
       
        font = pygame.font.SysFont(None, 40)
        
        self.ui.add(Button(
            pos=(0.25, 0.5),
            size=(200, 50),
            text="Play",
            font=font,
            on_click=self.start_game,
            anchor="center"
        ))
        
    def start_game(self):
        print("Cambiando a gameplay")
        self.game.state_manager.set_state("game")       
        
    def handle_events(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    print("Start Game")
                    
    def update(self, ctx):
        self.ui.update(ctx)
        
        if ctx.input.is_key_pressed(pygame.K_RETURN):
            print("Start Game")
        if ctx.input.is_mouse_pressed(1):
            print("Click in Menu")
    
    def draw(self, surface):
        surface.fill((30, 30, 30))
        self.ui.draw(surface)