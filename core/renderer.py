import pygame

class Renderer:
    def __init__(self, base_size=(640, 360), window_size=(1280, 720)):
        self.base_width, self.base_height = base_size
        self.screen = pygame.display.set_mode(window_size)
        self.base_surface = pygame.Surface(base_size)
        
        self.mode = "windowed" 
        
        self.scale = 1
        self.offset_x = 0
        self.offset_y = 0
        self.fullscreen = False
        
        self._recalculate()
        
    def set_display_mode(self, mode, resolution=None):
        self.mode = mode
        if mode == "fullscreen":
            info = pygame.display.Info()
            width, height = info.current_w, info.current_h
            
            self.screen = pygame.display.set_mode((width, height), pygame.FULLSCREEN)    
    
        else:
            w, h = resolution if resolution else (1280, 720)
            self.screen = pygame.display.set_mode((w, h))
        
        self._recalculate()
        
    def change_resolution(self, value):
        if self.mode == "fullscreen":
            return
        
        if value == "640x360":
            self.set_display_mode("windowed", (640, 360))
        elif value == "1280x720":
            self.set_display_mode("windowed", (1280, 720))
        elif value == "1920, 1080":
            self.set_display_mode("windowed", (1920, 1080))
            
            
    def _recalculate(self):
        w, h = self.screen.get_size()
        
        scale_x = w // self.base_width
        scale_y = h // self.base_height
        
        self.scale = max(1, min(scale_x, scale_y))
    
        render_w = self.base_width * self.scale
        render_h = self.base_height * self.scale
        
        self.offset_x = (w - render_w) // 2
        self.offset_y = (h - render_h) // 2
    
    def get_surface(self):
        return self.base_surface    
    
    def screen_to_world(self, pos):
        x, y = pos
        
        x -= self.offset_x
        y -= self.offset_y
        
        x = x // self.scale
        y = y // self.scale
        
        return (x, y)
    
    def present(self):
        scaled_surface = pygame.transform.scale(self.base_surface, (self.base_width * self.scale, self.base_height * self.scale))
        
        self.screen.fill((0, 0, 0))
        self.screen.blit(scaled_surface, (self.offset_x, self.offset_y))
        
        pygame.display.flip()