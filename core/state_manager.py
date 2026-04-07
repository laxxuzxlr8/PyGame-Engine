class StateManager:
    def __init__(self):
        self.states = {}
        self.current_state = None
        
    def add_state(self, name, state):
        self.states[name] = state
        
    def set_state(self, name):
        if name in self.states:
            self.current_state = self.states[name]
        else:
            print(f"[StateManager] State '{name}' do not exist.")
    
    def handle_events(self, ctx):
        if self.current_state and hasattr(self.current_state, "handle_events"):
            self.current_state.handle_events(ctx)
            
    def update(self, ctx):
        if self.current_state:
            self.current_state.update(ctx)
            
    def draw (self, ctx):
        if self.current_state:
            self.current_state.draw(ctx)