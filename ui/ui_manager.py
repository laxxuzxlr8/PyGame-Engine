class UIManager:
    def __init__(self):
        self.elements = []
        
    def add(self, element):
        self.elements.append(element)
        
    def update(self, ctx):
        for e in self.elements:
            e.update(ctx)
            
    def draw(self, surface):
        for e in self.elements:
            e.draw(surface)