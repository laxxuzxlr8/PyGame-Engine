class UIElement:
    def __init__(self, pos=(0, 0), anchor="topleft"):
        self.pos = pos
        self.anchor = anchor
        self.parent = None
    
    def update(self, ctx):
        pass
    
    def draw(self, surface):
        pass