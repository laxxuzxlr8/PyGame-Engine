import pygame
import sys

from core.renderer import Renderer
from core.input_manager import InputManager
from core.time import Time
from core.state_manager import StateManager
from core.context import Context

from states.menu_state import MenuState
from states.options_state import OptionsState

from core.config import FPS, SCREEN_WIDTH, SCREEN_HEIGHT



class Game:
    def __init__(self):
        pygame.init()
    
        self.screen = pygame.display.set_mode(
            (SCREEN_WIDTH, SCREEN_HEIGHT)
        )
        pygame.display.set_caption("Dungeon's Cards")

        self.clock = pygame.time.Clock()
        self.running = True
        
        self.renderer = Renderer(self.screen)
        self.input = InputManager()
        self.state_manager = StateManager()
        self.time = Time()
        
        self.ctx = Context(
            renderer=self.renderer,
            input_manager=self.input,
            state_manager=self.state_manager,
            time_manager=self.time
        )
        
        self.state_manager.add_state("menu", MenuState(self))
        self.state_manager.add_state("options", OptionsState(self))
        self.state_manager.set_state("menu")
    
    def run(self):
        while self.running:
            
            events = pygame.event.get()
            
            dt = self.clock.tick(FPS)
        
            self.time.update(dt)
            self.input.process_events(events)
            
            for event in events:
                if event.type == pygame.QUIT:
                    self.running = False
            
            self.state_manager.handle_events(self.ctx)
            self.state_manager.update(self.ctx)
            self.state_manager.draw(self.ctx)
            
            self.renderer.present()
        
        pygame.quit()
        sys.exit()
        