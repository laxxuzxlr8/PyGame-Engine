import pygame
from ui.button import Button

class TabButton(Button):
    def __init__(self, pos, size, text, font, on_click, anchor="topleft"):
        super().__init__(pos, size, text, font, on_click, anchor)
        
        self.active = False
        
        self.active_color = (70, 130, 180)
       
    def draw(self, surface):
        if self.active:
            color = self.active_color
        else:
            color = self.colors[self.state]
        
        pygame.draw.rect(surface, color, self.rect, border_top_right_radius=6, border_top_left_radius=6)
        pygame.draw.rect(surface, (0, 0, 0), self.rect, 2, border_top_right_radius=6, border_top_left_radius=6)
        
        self.label.draw(surface)
        
        if self.active:
            pygame.draw.rect(
                surface,
                (255, 255, 255),
                (self.rect.x, self.rect.bottom - 4, self.rect.width, 4)
            )