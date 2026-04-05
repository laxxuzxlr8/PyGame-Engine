class Context:
    def __init__(self, input_manager, renderer, dt):
        self.input = input_manager
        self.renderer = renderer
        self.dt = dt