import pygame
from ui.ui_element import UIElement
from ui.layout import apply_anchors

class Slider(UIElement):
    def __init__(self, pos, size, min_value=0.0, max_value=1.0, value=1.0, on_change=None, anchor="topleft"):
        super().__init__(pos, anchor)
        
        self.size = size
        self.rect = pygame.Rect(0, 0, size[0], size[1])
        
        self.min = min_value
        self.max = max_value
        self.value = value
        
        self.on_change = on_change
        
        self.dragging = False
        self.hover = False
        self.enabled = True
        
        self.colors = {
            "track": (70, 70, 70),
            "fill": (100, 200, 120),
            "knob": (220, 220, 220),
            "hover": (255, 255, 255),
            "disabled": (40, 40, 40)
        }
        self.knob_radius = 6
        self._last_value = value
        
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
            return
        self.hover = self.rect.collidepoint(mouse_pos)
        
        if mouse_down:
            if self.hover or self.dragging:
                self.dragging = True
                self._set_value_from_mouse(mouse_pos[0])
        else:
            self.dragging = False
            
        if self.value != self._last_value:
            self._last_value = self.value
            if self.on_change:
                self.on_change(self.value)
        
    def _set_value_from_mouse(self, mx):
        relative_x = mx - self.rect.x
        t = relative_x / self.rect.width
        t= max(0.0, min(1.0, t))       
        self.value = self.min + (self.max - self.min) * t
            
    def set_value(self, value):
        self.value = max(self.min, min(self.max, value))
        self._last_value = self.value
            
    def draw(self, surface):
        pygame.draw.rect(surface, self.colors["track"], self.rect, border_radius=4)
        
        t = (self.value - self.min) / (self.max - self.min)
        fill_width = int(t * self.rect.width)
        
        fill_rect = pygame.Rect(
            self.rect.x,
            self.rect.y,
            fill_width,
            self.rect.height
        )
        pygame.draw.rect(surface, self.colors["fill"], fill_rect, border_radius=4)
        
        knob_x = self.rect.x + fill_width
        knob_y = self.rect.centery
        
        color = self.colors["hover"] if (self.hover or self.dragging) else self.colors["knob"]
        pygame.draw.circle(surface, color, (knob_x, knob_y), self.knob_radius)
            
    def set_enabled(self, value: bool):
        self.enable = value
        
    def set_colors(self, colors_dict):
        self.colors.update(colors_dict)