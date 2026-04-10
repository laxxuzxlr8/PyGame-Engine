import pygame
from ui.ui_element import UIElement
from ui.layout import apply_anchors

class Panel(UIElement):
    def __init__(
        self, 
        pos, 
        size,
        anchor="topleft",
        layout="vertical",
        spacing=10,
        padding=10,
        aling="start"
    ):
        super().__init__(pos, anchor)
        
        self.size = size
        self.layout = layout
        self.spacing = spacing
        self.padding = padding
        self.aling = aling
        
        self.rect = pygame.Rect(0, 0, size[0], size[1])
        self.children = []
    
    def add(self, element):
        element.parent = self
        self.children.append(element)
        
    def _layout_children(self):
        if self.layout == "vertical":
            y = self.rect.y + self.padding
            
            for child in self.children:
                if self.aling == "start":
                    x = self.rect.x + self.padding
                elif self.aling == "center":
                    x = self.rect.centerx - child.rect.width // 2
                elif self.aling == "end":
                    x = self.rect.right - self.padding - child.rect.width
                    
                child.rect.topleft = (x, y)
                y += child.rect.height + self.spacing
                
        elif self.layout == "horizontal":
            # x = self.rect.x + self.padding
            count = len(self.children)
            if count == 0:
                return
            
            total_width = sum(child.rect.width for child in self.children)
            available_width = self.rect.width - self.padding * 2
                
            if self.aling == "space_between" and count > 1:
                space = (available_width - total_width) / (count - 1)
                x = self.rect.x + self.padding
                
                for child in self.children:
                    y = self.rect.centery - child.rect.height // 2
                    child.rect.topleft = (x, y)
                    x += child.rect.width + space
                    
            elif self.aling == "space_around":
                space = (available_width - total_width) / (count + 1)
                x = self.rect.x + self.padding + space
                
                for child in self.children:
                    y = self.rect.centery - child.rect.height // 2    
                    child.rect.topleft = (x, y)
                    x += child.rect.width + space
                    
            else:
                x = self.rect.x + self.padding
                
                for child in self.children:
                    if self.aling == "start":
                        y = self.rect.y + self.padding
                    elif self.aling == "center":
                        y = self.rect.centery - child.rect.height // 2
                    elif self.aling == "end":
                        y = self.rect.bottom - self.padding - child.rect.height
                    else:
                        y = self.rect.y - self.padding
                        
                    child.rect.topleft = (x, y)
                    x += child.rect.width + self.spacing
                    
    def update(self, ctx):
        renderer = ctx.get("renderer")
        
        if self.parent is None:
            self.rect = apply_anchors(
                self.rect,
                self.pos,
                self.anchor,
                renderer.base_surface.get_size()
            )
        self._layout_children()
            
        for child in self.children:
            child.update(ctx)
            
    def draw(self, surface):
        pygame.draw.rect(surface, (50, 50, 50), self.rect)
        pygame.draw.rect(surface, (0, 255, 0), self.rect, 1)
        
        for child in self.children:
            child.draw(surface)
            