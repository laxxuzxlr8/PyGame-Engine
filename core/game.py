import pygame
import sys

from core.renderer import Renderer
from core.input_manager import InputManager
from core.time import Time
from core.state_manager import StateManager
from core.context import Context
from core.audio_manager import AudioManager

from states.menu_state import MenuState
from states.options_state import OptionsState

from core.settings import Settings



class Game:
    def __init__(self):
        pygame.init()
        pygame.mixer.init()        
                
        pygame.display.set_caption("Dungeon's Cards")

        self.ctx = Context()
        self.clock = pygame.time.Clock()
        self.running = True
        
        self.state = StateManager()
        self.renderer = Renderer()
        self.input = InputManager()
        self.time = Time()
        self.audio = AudioManager()
        self.settings = Settings()
        self.settings.load()
        
        
        self.ctx.register("state", self.state)
        self.ctx.register("renderer", self.renderer) 
        self.ctx.register("input", self.input) 
        self.ctx.register("time", self.time) 
        self.ctx.register("audio", self.audio) 
        self.ctx.register("settings", self.settings) 
        self.audio.bind(self.settings)
        self.state.bind(self.ctx)
        
        self.state.register("menu", MenuState)
        self.state.register("options", OptionsState)
        
        initial_state = self.state.create("menu")
        self.state.stack.append(initial_state)
        initial_state.on_enter()
    
    def run(self):
        while self.running:
            
            events = pygame.event.get()
            
            dt = self.clock.tick(self.settings.fps)
        
            self.time.update(dt)
            self.input.process_events(events)
            
            for event in events:
                if event.type == pygame.QUIT:
                    self.running = False
            
            self.state.handle_events()
            self.state.update()
            self.state.draw()
            
            self.renderer.present()
        
        pygame.quit()
        sys.exit()
        