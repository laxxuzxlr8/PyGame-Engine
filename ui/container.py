from ui.panel import Panel

class Container(Panel):
    def __init__(self, pos, size, anchor="topleft", layout="vertical", spacing=10, padding=0, aling="start"):
        super().__init__(pos, size, anchor, layout, spacing, padding, aling)
        
    def draw(self, surface):
        for child in self.children:
            child.draw(surface)