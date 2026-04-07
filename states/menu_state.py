import pygame
from core.state import State
from ui.ui_manager import UIManager
from ui.button import Button

from core.entity_manager import EntityManager 
from entities.player import Player


class MenuState(State):
    def __init__(self, game):
        self.game = game
        self.ui = UIManager()
       
        font = pygame.font.SysFont("Arial", 40)
        
        self.ui.add(Button(
            pos=(0.5, 0.5),
            size=(200, 50),
            text="Options",
            font=font,
            on_click=self.options,
            anchor="center"
        ))
        
        self.entity = EntityManager()
        self.player = Player((200, 200))
        self.entity.add(self.player)
        
    def options(self):
        print("Changing to options")
        self.game.state_manager.set_state("options")       
        
    def handle_events(self, ctx):
        pass
                    
    def update(self, ctx):
        self.ui.update(ctx)
        
        self.entity.update(ctx)
        
        if ctx.input.is_key_pressed(pygame.K_RETURN):
            print("Start Game")
        if ctx.input.is_mouse_pressed(1):
            print("Click in Menu")
    
    def draw(self, ctx):
        surface = ctx.renderer.get_surface()
        surface.fill((30, 30, 30))
        self.ui.draw(surface)
        
        self.entity.draw(surface)