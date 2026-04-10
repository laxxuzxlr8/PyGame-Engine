import pygame
from core.entity import Entity

class Player(Entity):
    def __init__(self, pos):
        super().__init__(pos)
        
        self.size = [40, 40]
        self.speed = 250
        
    def update(self, ctx):
        dx, dy = 0, 0
        
        input = ctx.get("input")
        time = ctx.get("time")
        
        if input.is_key_down(pygame.K_a):
            dx -= 1
        if input.is_key_down(pygame.K_d):
            dx += 1
        if input.is_key_down(pygame.K_w):
            dy -= 1
        if input.is_key_down(pygame.K_s):
            dy += 1
            
        if dx != 0 or dy != 0:
            length = (dx**2 + dy**2) ** 0.5
            dx /= length
            dy /= length
        
        dt = time.dt if time else 0.016
        
        self.pos[0] += dx * self.speed * dt
        self.pos[1] += dy * self.speed * dt
        
    def draw(self, surface):
        pygame.draw.rect(surface, (0, 200, 255), self.rect)