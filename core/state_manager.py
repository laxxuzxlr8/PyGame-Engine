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
    
    def handle_events(self, events):
        if self.current_state and hasattr(self.current_state, "handle_events"):
            self.current_state.handle_events(events)
            
    def update(self, ctx):
        if self.current_state:
            self.current_state.update(ctx)
            
    def draw (self, surface):
        if self.current_state:
            self.current_state.draw(surface)