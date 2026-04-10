class UIManager:
    def __init__(self):
        self.elements = []
        
    def add(self, element):
        element.ui_manager = self
        self.elements.append(element)
    
    def remove(self, element):
        if element in self.elements:
            self.elements.remove(element)
            
    def clear(self):
        self.elements.clear()
    
    def update(self, ctx):
        for e in self.elements:
            if getattr(e, "visible", True) and getattr(e, "enabled", True):
                e.update(ctx)
            
    def draw(self, surface):
        for e in self.elements:
            if getattr(e, "visible", True):
                e.draw(surface)