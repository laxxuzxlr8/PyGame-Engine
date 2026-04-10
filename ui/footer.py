import pygame
from ui.ui_element import UIElement
from ui.layout import apply_anchors
from ui.container import Container
from ui.button import Button

class Footer(UIElement):
    def __init__(self, pos, size, font, on_back=None, on_apply=None, on_reset=None, anchor="bottomleft"):
        super().__init__(pos, anchor)
        
        self.size = size
        self.rect = pygame.Rect(0, 0, size[0], size[1])
        
        self.container = Container(
            (0, 0),
            size,
            layout="horizontal",
            spacing=10,
            padding=10,
            aling="space_around"
        )
        self.container.parent = self
        
        self.btn_back = Button(
            (0, 0), (120, 35), "Back", font, on_click=on_back
        )
        self.btn_apply = Button(
            (0, 0), (120, 35), "Apply", font, on_click=on_apply
        )
        self.btn_reset = Button(
            (0, 0), (120, 35), "Reset", font, on_click=on_reset
        )
        
        self.container.add(self.btn_back)
        self.container.add(self.btn_apply)
        self.container.add(self.btn_reset)
        
    def update(self, ctx):
        renderer = ctx.get("renderer")
        
        if self.parent is None:
            self.rect = apply_anchors(
                self.rect,
                self.pos,
                self.anchor,
                renderer.base_surface.get_size()
            )
        self.container.rect.topleft = self.rect.topleft
        self.container.update(ctx)
        
    def draw(self, surface):
        pygame.draw.rect(surface, (40, 40, 40), self.rect)
        pygame.draw.rect(surface, (0, 255, 0), self.rect, 2)
        self.container.draw(surface)
