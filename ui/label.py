import pygame
from ui.ui_element import UIElement
from ui.layout import apply_anchors

class Label(UIElement):
    def __init__(
        self, 
        text,
        font,
        color=(255, 255, 255),
        pos=(0, 0), 
        anchor="topleft"
    ):
        super().__init__(pos, anchor)
        
        self.text = text
        self.font = font
        self.color = color
        
        self._image = None
        self._dirty = True
        
        self.rect = pygame.Rect(0, 0, 0, 0)
        
        self._render()
        
    def _render(self):
        self._image = self.font.render(self.text, True, self.color)
        self.rect.size = self._image.get_size()
        self._dirty = False
        
    def set_text(self, new_text):
        if new_text != self.text:
            self.text = new_text
            self._dirty = True
            
    def set_color(self, color):
        if color != self.color:
            self.color = color
            self._dirty = True
        
    def update(self, ctx):
        renderer = ctx.get("renderer")
        
        if self._dirty:
            self._render()
            
        if self.parent is None:
            self.rect = apply_anchors(
                self.rect,
                self.pos,
                self.anchor,
                renderer.base_surface.get_size()
            )
    
    def draw(self, surface):
        if self._image:
            surface.blit(self._image, self.rect)
            
        pygame.draw.rect(surface, (0, 255, 0), self.rect, 1)