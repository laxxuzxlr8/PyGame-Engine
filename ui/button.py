import pygame
from ui.ui_element import UIElement
from ui.layout import apply_anchors
from ui.label import Label


class Button(UIElement):
    def __init__(self, pos, size, text, font, on_click=None, anchor="topleft"):
        super().__init__(pos, anchor)
        
        self.size = size
        self.rect = pygame.Rect(0, 0, size[0], size[1])
        
        self.on_click = on_click
        
        self.state = "idle"
        self.enabled = True
        
        self.colors = {
            "idle": (70, 70, 70),
            "hover": (100, 100, 100),
            "pressed": (150, 150, 150),
            "disabled": (40, 40, 40)
        }
        
        self.label = Label(text, font, anchor="center")
        self.label.parent = self
            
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
        
        mouse_down = input.mouse_buttons_down
        mouse_pressed = input.mouse_pressed
        mouse_released = input.mouse_released
        
        if not self.enabled:
            self.state = "disabled"
            return
        
        hovered = self.rect.collidepoint(mouse_pos)
        
        if hovered:
            if mouse_down:
                self.state = "pressed"
            else:
                self.state = "hover"
                
            if hovered and mouse_pressed:
                pass
            if hovered and mouse_released:
                if self.on_click:
                    self.on_click()
    
        else:
            self.state = "idle"
            
        self.label.rect.center = self.rect.center
        self.label.update(ctx)
                
    def draw(self, surface):
        color = self.colors[self.state]
        
        pygame.draw.rect(surface, color, self.rect, border_radius=6)
        pygame.draw.rect(surface, (0, 0, 0), self.rect, 2, border_radius=6)
        
        self.label.draw(surface)
        
    def set_enable(self, value: bool):
        self.enabled = value
        
    def set_text( self, text):
        self.label.set_text(text)
        
    def set_colors(self, colors_dict):
        self.colors.update(colors_dict)