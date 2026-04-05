import pygame
from core.config import BASE_WIDTH, BASE_HEIGHT, SCREEN_WIDTH, SCREEN_HEIGHT

class Renderer:
    def __init__(self, screen):
        self.base_surface = pygame.Surface((BASE_WIDTH, BASE_HEIGHT))
        self.screen = screen
        self.scale = 1
        self.offset = (0, 0)
        
    def get_surface(self):
        return self.base_surface
    
    def present(self):
        screen_w, screen_h = self.screen.get_size()
        
        scale = max(1 , min(
            screen_w // BASE_WIDTH, 
            screen_h // BASE_HEIGHT
        ))
        
        new_w = 640 * scale
        new_h = 360 * scale
        
        scaled = pygame.transform.scale(
            self.base_surface,
            (new_w, new_h)
        )
        x = (screen_w - new_w) // 2
        y = (screen_h - new_h) // 2
        
        self.scale = scale
        self.offset = (x, y)
        
        # self.screen.fill((20, 20, 20))
        self.screen.blit(scaled, (x, y))
        
        pygame.display.flip()