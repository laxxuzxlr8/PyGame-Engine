import pygame

class StateManager:
    def __init__(self):
        self.ctx = None
        # Stack de estados
        self.stack = []
        # Registro de estados (preload)
        self.registry = {}
        
        # Transición       
        self.transitioning = False
        self.transition_alpha = 0
        self.transition_speed = 10
        self._next_state = None
        self._mode = None   # "set", "push", "pop"
    
    def bind(self, ctx):
        self.ctx = ctx   
    # Preload
    def register(self, name, state_class):
        self.registry[name] = state_class
        
    def create(self, name):
        if name not in self.registry:
            raise ValueError(f"State '{name}' do not exist.")
        return self.registry[name](self.ctx)
    
    # Current
    def get_current(self):
        if not self.stack:
            return None
        return self.stack[-1]
    
    def _resolve_state(self, state):
        if isinstance(state, str):
            return self.create(state)
        return state
    
    # Cambios de stado (con transición)
    def set_state(self, state):
        state = self._resolve_state(state)
        self._start_transition(state, mode="set")
    
    def push_state(self, state):
        state = self._resolve_state(state)
        self._start_transition(state, mode="push")
        
    def pop_state(self):
        self._start_transition(None, mode="pop")

    # Transición
    def _start_transition(self, state, mode):
        if self.transitioning:
            return
        
        self.transitioning = True
        self.transition_alpha = 0
        self._next_state = state
        self._mode = mode
        
    def _apply_transition(self):
        #Fade out -> cambio -> fade in
        if self._mode in ("set", "push", "pop"):
            self.transition_alpha += self.transition_speed
            
            if self.transition_alpha >= 255:
                self.transition_alpha = 255
                
                if self._mode == "set":
                    if self.stack:
                        self.stack[-1].on_exit()
                        self.stack.pop()
                        
                    self.stack.append(self._next_state)
                    self.stack[-1].on_enter()
                    
                elif self._mode == "push":    
                    if self.stack:
                        self.stack[-1].on_exit()
                        
                    self.stack.append(self._next_state)
                    self.stack[-1].on_enter()
                    
                elif self._mode == "pop":     
                    if self.stack:
                        self.stack[-1].on_exit()
                        self.stack.pop()
                    
                    if self.stack:
                        self.stack[-1].on_enter()
                        
                self._mode = "fade_in"
                    
        elif self._mode == "fade_in":
            self.transition_alpha -= self.transition_speed
                
            if self.transition_alpha <= 0:
                self.transition_alpha = 0
                self.transitioning = False
    
    #Update / Draw
    def handle_events(self):
        state = self.get_current()
        if state:
            state.handle_events()
            
    def update(self):
        if self.transitioning:
            self._apply_transition()
            
        state = self.get_current()
        if state:
            state.update()
            
    def draw (self):
        state = self.get_current()
        if state:
            state.draw()
            
        if self.transitioning:
            renderer = self.ctx.get("renderer")
            surface = renderer.get_surface()
            overlay = pygame.Surface(surface.get_size())
            overlay.fill((0, 0, 0))
            overlay.set_alpha(self.transition_alpha)
            surface.blit(overlay, (0, 0))