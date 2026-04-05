import pygame
from ui.ui_element import UIElement
from ui.layout import apply_anchors


class Button(UIElement):
    def __init__(self, pos, size, text, font, on_click, anchor="center"):
        super().__init__(pos, anchor)
        
        self.size = size
        self.text = text
        self.font = font
        self.on_click = on_click
        
        self.rect = pygame.Rect(0, 0, size[0], size[1])
        self.hovered = False
        
    def update(self, ctx):
        self.rect = apply_anchors(
            self.rect,
            self.pos,
            self.anchor,
            ctx.renderer.base_surface.get_size()
        )
        mouse_pos = ctx.input.get_mouse_pos_world(ctx.renderer)
        
        self.hovered = self.rect.collidepoint(mouse_pos)
        if self.hovered and ctx.input.is_mouse_pressed(1):
            self.on_click()
            
    def draw(self, surface):
        color = (200, 0, 0) if self.hovered else (120, 0, 0)
        
        pygame.draw.rect(surface, color, self.rect)
        text_surf = self.font.render(self.text, True, (255, 255, 255))
        surface.blit(text_surf, (self.rect.x + 10, self.rect.y + 10))