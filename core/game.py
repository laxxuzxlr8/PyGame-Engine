import pygame
import sys
from core.renderer import Renderer
from core.config import FPS, SCREEN_WIDTH, SCREEN_HEIGHT

from core.state_manager import StateManager
from states.menu_state import MenuState

from core.input_manager import InputManager

from core.context import Context

class Game:
    def __init__(self):
        pygame.init()
    
        self.screen = pygame.display.set_mode(
            (SCREEN_WIDTH, SCREEN_HEIGHT)
        )
        pygame.display.set_caption("Dungeon's Cards")

        self.state_manager = StateManager()
        self.state_manager.add_state("menu", MenuState(self))
        self.state_manager.set_state("menu")
        
        self.input = InputManager()

        self.clock = pygame.time.Clock()
        self.running = True
        
        self.renderer = Renderer(self.screen)
        
    def handle_events(self):
        events = pygame.event.get()
        
        for event in events:
            if event.type == pygame.QUIT:
                self.running = False
        
        self.input.process_events(events)
        self.state_manager.handle_events(events)
                
    def update(self, dt):
        ctx = Context(self.input, self.renderer, dt)
        self.state_manager.update(ctx)
    
    def draw(self):
        surface = self.renderer.get_surface()
        surface.fill((30, 30, 30))
        
        self.state_manager.draw(surface)
        
        self.renderer.present()
    
    def run(self):
        while self.running:
            
            dt = self.clock.tick(FPS)
            
            self.handle_events()
            self.update(dt)
            self.draw()
        
        pygame.quit()
        sys.exit()
        