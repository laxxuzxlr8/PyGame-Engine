class Context:
    def __init__(self, input_manager, renderer, state_manager, time_manager):
        self.input = input_manager
        self.renderer = renderer
        self.state = state_manager
        self.time = time_manager
        
        self.data = {}