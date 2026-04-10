from ui.button import Button

class SelectBox(Button):
    def __init__(self, pos, size, options, font, on_change = None, anchor="topleft"):
        super().__init__(pos, size, options[0], font, anchor = anchor)
        
        self.options = options
        self.index = 0
        self.on_change = on_change
        
        self.set_text(self.options[self.index])
        self.on_click = self.next_options
        
    def next_options(self):
        self.index = (self.index + 1) % len(self.options)
        self.set_text(self.options[self.index])
        
        if self.on_change:
            self.on_change(self.get_value())
        
    def get_value(self):
        return self.options[self.index]