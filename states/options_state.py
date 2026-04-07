import pygame
from core.state import State
from ui.ui_manager import UIManager
from ui.button import Button
from ui.panel import Panel
from ui.label import Label

class OptionsState(State):
    def __init__(self, game):
        self.game = game
        
        self.ui = UIManager()
        
        font = pygame.font.SysFont("Arial", 20)
        
        panel = Panel(
            pos=(0.5, 0.5),
            size=(620, 300),
            anchor="center",
            layout="vertical",
            spacing=15,
            padding=20,
            aling="start"
        )
        btn1 = Button((0, 0), (100, 40), "GENERAL", font, self.general)
        btn2 = Button((0, 0), (100, 40), "VIDEO", font, self.video)
        btn3 = Button((0, 0), (100, 40), "SOUND", font, self.sound)
        btn4 = Button((0, 0), (100, 40), "CONTROLS", font, self.controls)
        btn5 = Button((0, 0), (100, 40), "Back", font, self.back)
        
        for b in [btn1, btn2, btn3, btn4, btn5]:
            panel.add(b)
            
        label = Label(
            text="Options",
            font=font,
            pos=(0.5, 0.05),
            anchor="center"
        ) 
        
        
        self.ui.add(panel)
        self.ui.add(label)
            
        # self.panel._layout_vertical()
        
    def general(self):
        print("General settings")
    
    def video(self):
        print("Video settings")
        
    def sound(self):
        print("Sound settings")
        
    def controls(self):
        print("Controls settings")
        
    def back(self):
        self.game.state_manager.set_state("menu")
    
    # def handle_events(self, events):
    #     self.ui.handle_events(events)
        
    def update(self, ctx):
        self.ui.update(ctx)
        
        if ctx.input.is_key_pressed(pygame.K_RETURN):
            print("Start Game")
        if ctx.input.is_mouse_pressed(1):
            print("Click in Options")
        
    def draw(self, ctx): 
        surface = ctx.renderer.get_surface()
        surface.fill((0, 0, 255))
        self.ui.draw(surface)