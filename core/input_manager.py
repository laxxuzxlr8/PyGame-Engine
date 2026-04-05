import pygame

class InputManager:
    def __init__(self):
        self.keys_down = set()
        self.keys_pressed = set()
        self.keys_released = set()
        
        self.mouse_buttons_down = set()
        self.mouse_pressed = set()
        self.mouse_released = set()
        
        self.mouse_pos = (0, 0)
        
    def process_events(self, events):
        self.keys_pressed.clear()
        self.keys_released.clear()
        self.mouse_pressed.clear()
        self.mouse_released.clear()
        
        self.mouse_pos = pygame.mouse.get_pos()
        
        for event in events:
            if event.type == pygame.KEYDOWN:
                self.keys_down.add(event.key)
                self.keys_pressed.add(event.key)
            
            if event.type == pygame.KEYUP:
                self.keys_down.discard(event.key)
                self.keys_released.add(event.key)
                
            if event.type == pygame.MOUSEBUTTONDOWN:
                self.mouse_buttons_down.add(event.button)
                self.mouse_pressed.add(event.button)
                
            if event.type == pygame.MOUSEBUTTONUP:
                self.mouse_buttons_down.discard(event.button)
                self.mouse_released.add(event.button)
                
    def is_key_down(self, key):
        return key in self.keys_down
    
    def is_key_pressed(self, key):
        return key in self.keys_pressed
    
    def is_key_released(self, key):
        return key in self.keys_released
    
    def is_mouse_down(self, button):
        return button in self.mouse_buttons_down
    
    def is_mouse_pressed(self, button):
        return button in self.mouse_pressed
    
    def get_mouse_pos(self):
        return self.mouse_pos
    
    def get_mouse_pos_world(self, renderer):
        mx, my = self.mouse_pos
        
        ox, oy = renderer.offset
        scale = renderer.scale
        
        return(
            (mx - ox) // scale,
            (my - oy) // scale
        )