import pygame

class Entity:
    def __init__(self, pos=(0, 0)):
        self.pos = list(pos)
        self.size = [0, 0]
        
        self.active = True
        self.visible = True
        
    @property
    def rect(self):
        return pygame.Rect(int(self.pos[0]), int(self.pos[1]), int(self.size[0]), int(self.size[1]))
    
    def update(self, ctx):
        pass
    
    def draw(self, surface):
        pass