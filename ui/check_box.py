import pygame
from ui.ui_element import UIElement
from ui.layout import apply_anchors

class CheckBox(UIElement):
    def __init__(self, pos, size=20, checked=False, on_change=None, anchor="topleft"):
        super().__init__(pos, anchor)
        
        self.size = size
        self.rect = pygame.Rect( 0, 0, size, size)
        
        self.checked = checked
        self.on_change = on_change
            
    def update(self, ctx):
        renderer = ctx.get("renderer")
        input = ctx.get("input")
        
        if self.parent is None:
            self.rect = apply_anchors(
                self.rect,
                self.pos,
                self.anchor,
                renderer.base_surface.get_size()
            )
        
        mouse_pos = input.get_mouse_pos_world(renderer)
        
        mouse_released = input.mouse_released
        
        hovered = self.rect.collidepoint(mouse_pos)
        
        if hovered:
            if mouse_released:
                self.checked = not self.checked
                if self.on_change:
                    self.on_change()
                    
    def draw(self, surface):
        pygame.draw.rect(surface, (200, 200, 200), self.rect, 2)
        
        if self.checked:
            pygame.draw.line(surface, (255, 255, 255), self.rect.topleft, self.rect.bottomright, 2)
            pygame.draw.line(surface, (255, 255, 255), self.rect.topright, self.rect.bottomleft, 2)