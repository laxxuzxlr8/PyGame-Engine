class UIElement:
    def __init__(self, pos=(0, 0), anchor="topleft"):
        self.pos = pos
        self.anchor = anchor
        self.parent = None
        
        self.visible = True
        self.enabled = True
    
    def set_visible(self, value: bool):
        self.visible = value
    
    def set_enabled(self, value: bool):
        self.enabled(value)
            
    def update(self, ctx):
        pass
    
    def draw(self, surface):
        pass