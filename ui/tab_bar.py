from ui.panel import Panel

class TabBar(Panel):
    def __init__(self, pos, size):
        super().__init__(
            pos, 
            size, 
            layout="vertical",
            spacing=10,
            padding=10,)
        
    def add_button(self, button):
        self.children.append(button)