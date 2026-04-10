import pygame
import sys
from core.state import State
from ui.ui_manager import UIManager
from ui.button import Button
from ui.panel import Panel
from ui.label import Label

from core.entity_manager import EntityManager 
from entities.player import Player


class MenuState(State):
    def __init__(self, ctx):
        self.ctx = ctx
        self.ui = UIManager()
        title_font = pygame.font.SysFont("UnifrakturCook", 60)
        font = pygame.font.SysFont("Arial", 20)
        
        self.title = Label(
            text="Dungeon's Identity",
            font=title_font,
            pos=(0.5, 0.25),
            anchor="center"
        ) 
        
        self.menu_panel = Panel(
            pos=(0.5, 0.65),
            size=(240, 165),
            anchor="center",
            aling="center",
            spacing=5,
            padding=5
        )
        
        new_game_button = Button(
            pos=(0.5, 0.5),
            size=(230, 35),
            text="New Game",
            font=font,
            on_click=self.start_new_game,
            anchor="center"
        )
        options_button = Button(
            pos=(0.5, 0.5),
            size=(230, 35),
            text="Options",
            font=font,
            on_click=self.go_options,
            anchor="center"
        )
        credits_button = Button(
            pos=(0.5, 0.5),
            size=(230, 35),
            text="Credits",
            font=font,
            on_click=self.go_credits,
            anchor="center"
        )
        quit_button = Button(
            pos=(0.5, 0.5),
            size=(230, 35),
            text="Quit",
            font=font,
            on_click=self.exit,
            anchor="center"
        )
        for b in [new_game_button, options_button, credits_button, quit_button]:
            self.menu_panel.add(b)   
        
        self.ui.add(self.title)
        self.ui.add(self.menu_panel)
        
        self.entity = EntityManager()
        self.player = Player((200, 200))
        self.entity.add(self.player)
        
    def start_new_game(self):
        print("In development, Comming soon...")
        
    def go_options(self):
        print("Changing to options")
        self.ctx.services["state"].set_state("options")
               
    def go_credits(self):
        print("In development, Comming soon...")
        
    def exit(self):
        pygame.quit()
        sys.exit()
        
    def on_enter(self):
        print("Enter Menu")
    
    def on_exit(self):
        print("Exit Menu")
    
    def handle_events(self):
        pass
                    
    def update(self):
        self.ui.update(self.ctx)
        
        self.entity.update(self.ctx)
        
    def draw(self):
        renderer = self.ctx.get("renderer")
        surface = renderer.get_surface()
        surface.fill((30, 30, 30))
        
        self.ui.draw(surface)
        self.entity.draw(surface)